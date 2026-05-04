import { randomUUID } from "node:crypto";

const RETRYABLE_STATUS = new Set([408, 429, 500, 502, 503, 504]);

export class FraudApiError extends Error {
  constructor({ statusCode, code, message, details, requestId }) {
    super(message);
    this.name = "FraudApiError";
    this.statusCode = statusCode;
    this.code = code;
    this.details = details || {};
    this.requestId = requestId || null;
  }
}

export class FraudClient {
  constructor({ apiKey, baseUrl, timeoutMs = 5000, retries = 3, fetchImpl = fetch, sleep = defaultSleep }) {
    this.apiKey = apiKey;
    this.baseUrl = baseUrl.replace(/\/$/, "");
    this.timeoutMs = timeoutMs;
    this.retries = retries;
    this.fetchImpl = fetchImpl;
    this.sleep = sleep;
  }

  createCustomer(payload, options = {}) {
    return this.request("POST", "/api/v1/customers", payload, options);
  }

  createTransaction(payload, options = {}) {
    return this.request("POST", "/api/v1/transactions", payload, options);
  }

  evaluateFraud(payload, options = {}) {
    return this.request("POST", "/api/v1/fraud-decisions/evaluate", payload, options);
  }

  listRiskRules() {
    return this.request("GET", "/api/v1/risk-rules");
  }

  async request(method, path, payload, options = {}) {
    const isUnsafePost = method === "POST";
    const headers = {
      Authorization: `Bearer ${this.apiKey}`,
      Accept: "application/json",
      ...(payload !== undefined ? { "Content-Type": "application/json" } : {}),
      ...(options.headers || {}),
    };
    if (isUnsafePost) {
      headers["Idempotency-Key"] = options.idempotencyKey || headers["Idempotency-Key"] || randomUUID();
    }

    let lastError;
    for (let attempt = 0; attempt <= this.retries; attempt += 1) {
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), this.timeoutMs);
      try {
        const response = await this.fetchImpl(`${this.baseUrl}${path}`, {
          method,
          headers,
          body: payload === undefined ? undefined : JSON.stringify(payload),
          signal: controller.signal,
        });
        clearTimeout(timeout);
        if (response.ok) {
          return response.status === 204 ? null : response.json();
        }
        if (!RETRYABLE_STATUS.has(response.status) || attempt === this.retries) {
          throw await normalizeError(response);
        }
      } catch (error) {
        clearTimeout(timeout);
        lastError = error;
        if (error instanceof FraudApiError || attempt === this.retries) {
          throw error;
        }
      }
      await this.sleep(backoffMs(attempt));
    }
    throw lastError;
  }
}

async function normalizeError(response) {
  let body = {};
  try {
    body = await response.json();
  } catch {
    body = {};
  }
  const apiError = body.error || {};
  return new FraudApiError({
    statusCode: response.status,
    code: apiError.code || "api_error",
    message: apiError.message || "Request failed",
    details: apiError.details || {},
    requestId: body.request_id || response.headers.get("x-request-id"),
  });
}

function backoffMs(attempt) {
  return Math.min(1000, 100 * 2 ** attempt) + Math.floor(Math.random() * 25);
}

function defaultSleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}
