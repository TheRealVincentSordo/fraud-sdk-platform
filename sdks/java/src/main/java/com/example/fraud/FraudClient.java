package com.example.fraud;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

public class FraudClient {
    private static final Set<Integer> RETRYABLE = Set.of(408, 429, 500, 502, 503, 504);

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final int maxRetries;
    private final HttpClient httpClient;
    private final Sleeper sleeper;

    public interface Sleeper {
        void sleep(long millis) throws InterruptedException;
    }

    private FraudClient(Builder builder) {
        this.apiKey = builder.apiKey;
        this.baseUrl = stripTrailingSlash(builder.baseUrl);
        this.timeout = builder.timeout;
        this.maxRetries = builder.maxRetries;
        this.httpClient = builder.httpClient == null ? HttpClient.newHttpClient() : builder.httpClient;
        this.sleeper = builder.sleeper == null ? Thread::sleep : builder.sleeper;
    }

    public static Builder builder() {
        return new Builder();
    }

    public String createCustomer(String jsonBody) {
        return request("POST", "/api/v1/customers", jsonBody, null);
    }

    public String createTransaction(String jsonBody) {
        return request("POST", "/api/v1/transactions", jsonBody, null);
    }

    public String evaluateFraud(String jsonBody) {
        return request("POST", "/api/v1/fraud-decisions/evaluate", jsonBody, null);
    }

    public String listRiskRules() {
        return request("GET", "/api/v1/risk-rules", null, null);
    }

    public String request(String method, String path, String jsonBody, String idempotencyKey) {
        RuntimeException lastError = null;
        String postKey = "POST".equals(method) ? (idempotencyKey == null ? UUID.randomUUID().toString() : idempotencyKey) : null;

        for (int attempt = 0; attempt <= maxRetries; attempt++) {
            try {
                HttpRequest.Builder request = HttpRequest.newBuilder()
                    .uri(URI.create(baseUrl + path))
                    .timeout(timeout)
                    .header("Authorization", "Bearer " + apiKey)
                    .header("Accept", "application/json");
                if (postKey != null) {
                    request.header("Idempotency-Key", postKey);
                }
                if (jsonBody == null) {
                    request.method(method, HttpRequest.BodyPublishers.noBody());
                } else {
                    request.header("Content-Type", "application/json");
                    request.method(method, HttpRequest.BodyPublishers.ofString(jsonBody));
                }

                HttpResponse<String> response = httpClient.send(request.build(), HttpResponse.BodyHandlers.ofString());
                if (response.statusCode() >= 200 && response.statusCode() < 300) {
                    return response.body();
                }
                if (!RETRYABLE.contains(response.statusCode()) || attempt == maxRetries) {
                    throw normalizeError(response);
                }
            } catch (IOException | InterruptedException e) {
                if (e instanceof InterruptedException) {
                    Thread.currentThread().interrupt();
                }
                lastError = new RuntimeException(e);
                if (attempt == maxRetries) {
                    throw lastError;
                }
            }
            try {
                sleeper.sleep(Math.min(1000, 100L << attempt));
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                throw new RuntimeException(e);
            }
        }
        throw lastError;
    }

    private FraudApiError normalizeError(HttpResponse<String> response) {
        String body = response.body();
        return new FraudApiError(
            response.statusCode(),
            extract(body, "code", "api_error"),
            extract(body, "message", "Request failed"),
            Map.of(),
            extract(body, "request_id", null)
        );
    }

    private static String extract(String json, String key, String fallback) {
        if (json == null) {
            return fallback;
        }
        String marker = "\"" + key + "\"";
        int keyIndex = json.indexOf(marker);
        if (keyIndex < 0) {
            return fallback;
        }
        int colon = json.indexOf(':', keyIndex + marker.length());
        int firstQuote = json.indexOf('"', colon + 1);
        int secondQuote = json.indexOf('"', firstQuote + 1);
        if (colon < 0 || firstQuote < 0 || secondQuote < 0) {
            return fallback;
        }
        return json.substring(firstQuote + 1, secondQuote);
    }

    private static String stripTrailingSlash(String value) {
        return value.endsWith("/") ? value.substring(0, value.length() - 1) : value;
    }

    public static class Builder {
        private String apiKey;
        private String baseUrl = "http://localhost:8000";
        private Duration timeout = Duration.ofSeconds(5);
        private int maxRetries = 3;
        private HttpClient httpClient;
        private Sleeper sleeper;

        public Builder apiKey(String apiKey) {
            this.apiKey = apiKey;
            return this;
        }

        public Builder baseUrl(String baseUrl) {
            this.baseUrl = baseUrl;
            return this;
        }

        public Builder timeout(Duration timeout) {
            this.timeout = timeout;
            return this;
        }

        public Builder maxRetries(int maxRetries) {
            this.maxRetries = maxRetries;
            return this;
        }

        public Builder httpClient(HttpClient httpClient) {
            this.httpClient = httpClient;
            return this;
        }

        public Builder sleeper(Sleeper sleeper) {
            this.sleeper = sleeper;
            return this;
        }

        public FraudClient build() {
            if (apiKey == null || apiKey.isBlank()) {
                throw new IllegalArgumentException("apiKey is required");
            }
            return new FraudClient(this);
        }
    }
}
