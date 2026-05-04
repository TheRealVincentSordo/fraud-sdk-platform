import assert from "node:assert/strict";
import test from "node:test";

import { FraudApiError, FraudClient } from "../src/index.js";

function response(status, body = {}, headers = {}) {
  return {
    ok: status >= 200 && status < 300,
    status,
    headers: { get: (name) => headers[name.toLowerCase()] || null },
    json: async () => body,
  };
}

test("adds authorization header", async () => {
  let seen;
  const client = new FraudClient({
    apiKey: "secret",
    baseUrl: "http://example.test",
    fetchImpl: async (_url, options) => {
      seen = options.headers;
      return response(201, { id: "cust_1" });
    },
    sleep: async () => {},
  });

  await client.createCustomer({ external_id: "cust_1" });

  assert.equal(seen.Authorization, "Bearer secret");
});

test("retries 503 then succeeds", async () => {
  let calls = 0;
  const client = new FraudClient({
    apiKey: "secret",
    baseUrl: "http://example.test",
    retries: 2,
    fetchImpl: async () => {
      calls += 1;
      return calls === 1 ? response(503, {}) : response(201, { id: "cust_1" });
    },
    sleep: async () => {},
  });

  const result = await client.createCustomer({ external_id: "cust_1" });

  assert.equal(calls, 2);
  assert.equal(result.id, "cust_1");
});

test("does not retry 400", async () => {
  let calls = 0;
  const client = new FraudClient({
    apiKey: "secret",
    baseUrl: "http://example.test",
    fetchImpl: async () => {
      calls += 1;
      return response(400, { error: { code: "validation_error", message: "bad", details: {} } });
    },
    sleep: async () => {},
  });

  await assert.rejects(() => client.createCustomer({}), FraudApiError);
  assert.equal(calls, 1);
});

test("adds idempotency key for POST", async () => {
  let seen;
  const client = new FraudClient({
    apiKey: "secret",
    baseUrl: "http://example.test",
    fetchImpl: async (_url, options) => {
      seen = options.headers;
      return response(201, { id: "cust_1" });
    },
    sleep: async () => {},
  });

  await client.createCustomer({ external_id: "cust_1" });

  assert.ok(seen["Idempotency-Key"]);
});

test("normalizes API error", async () => {
  const client = new FraudClient({
    apiKey: "secret",
    baseUrl: "http://example.test",
    fetchImpl: async () => response(422, {
      error: { code: "validation_error", message: "Invalid", details: { field: "external_id" } },
      request_id: "req_1",
    }),
    sleep: async () => {},
  });

  await assert.rejects(
    () => client.createCustomer({}),
    (error) => error.statusCode === 422 && error.code === "validation_error" && error.requestId === "req_1",
  );
});
