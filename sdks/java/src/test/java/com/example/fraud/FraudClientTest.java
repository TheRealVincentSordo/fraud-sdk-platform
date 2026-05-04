package com.example.fraud;

import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.atomic.AtomicInteger;

public class FraudClientTest {
    public static void main(String[] args) throws Exception {
        addsAuthorizationHeader();
        retries503ThenSucceeds();
        doesNotRetry400();
        addsIdempotencyKey();
        normalizesApiError();
        System.out.println("Java SDK tests passed");
    }

    private static void addsAuthorizationHeader() throws Exception {
        List<String> auth = new ArrayList<>();
        withServer((server, url) -> {
            server.createContext("/api/v1/customers", exchange -> {
                auth.add(exchange.getRequestHeaders().getFirst("Authorization"));
                send(exchange, 201, "{\"id\":\"cust_1\"}");
            });
            client(url, 0).createCustomer("{\"external_id\":\"cust_1\"}");
        });
        assertEquals("Bearer secret", auth.get(0), "authorization header");
    }

    private static void retries503ThenSucceeds() throws Exception {
        AtomicInteger calls = new AtomicInteger();
        withServer((server, url) -> {
            server.createContext("/api/v1/customers", exchange -> {
                int call = calls.incrementAndGet();
                send(exchange, call == 1 ? 503 : 201, call == 1 ? "{}" : "{\"id\":\"cust_1\"}");
            });
            client(url, 2).createCustomer("{\"external_id\":\"cust_1\"}");
        });
        assertEquals(2, calls.get(), "retry count");
    }

    private static void doesNotRetry400() throws Exception {
        AtomicInteger calls = new AtomicInteger();
        withServer((server, url) -> {
            server.createContext("/api/v1/customers", exchange -> {
                calls.incrementAndGet();
                send(exchange, 400, "{\"error\":{\"code\":\"validation_error\",\"message\":\"bad\",\"details\":{}}}");
            });
            assertThrows(FraudApiError.class, () -> client(url, 2).createCustomer("{}"));
        });
        assertEquals(1, calls.get(), "400 call count");
    }

    private static void addsIdempotencyKey() throws Exception {
        List<String> keys = new ArrayList<>();
        withServer((server, url) -> {
            server.createContext("/api/v1/customers", exchange -> {
                keys.add(exchange.getRequestHeaders().getFirst("Idempotency-Key"));
                send(exchange, 201, "{\"id\":\"cust_1\"}");
            });
            client(url, 0).createCustomer("{\"external_id\":\"cust_1\"}");
        });
        assertTrue(keys.get(0) != null && !keys.get(0).isBlank(), "idempotency key");
    }

    private static void normalizesApiError() throws Exception {
        withServer((server, url) -> {
            server.createContext("/api/v1/customers", exchange -> send(exchange, 422, "{\"error\":{\"code\":\"validation_error\",\"message\":\"Invalid\",\"details\":{}},\"request_id\":\"req_1\"}"));
            try {
                client(url, 0).createCustomer("{}");
                throw new AssertionError("expected error");
            } catch (FraudApiError error) {
                assertEquals(422, error.statusCode, "status");
                assertEquals("validation_error", error.code, "code");
                assertEquals("req_1", error.requestId, "request id");
            }
        });
    }

    private static FraudClient client(String url, int retries) {
        return FraudClient.builder()
            .apiKey("secret")
            .baseUrl(url)
            .timeout(Duration.ofSeconds(2))
            .maxRetries(retries)
            .sleeper(ms -> {})
            .build();
    }

    private static void withServer(ServerTest test) throws Exception {
        HttpServer server = HttpServer.create(new InetSocketAddress(0), 0);
        server.start();
        try {
            test.run(server, "http://127.0.0.1:" + server.getAddress().getPort());
        } finally {
            server.stop(0);
        }
    }

    private static void send(com.sun.net.httpserver.HttpExchange exchange, int status, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        exchange.getResponseHeaders().add("Content-Type", "application/json");
        exchange.sendResponseHeaders(status, bytes.length);
        exchange.getResponseBody().write(bytes);
        exchange.close();
    }

    private static void assertEquals(Object expected, Object actual, String label) {
        if (!expected.equals(actual)) {
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        }
    }

    private static void assertTrue(boolean condition, String label) {
        if (!condition) {
            throw new AssertionError(label);
        }
    }

    private static void assertThrows(Class<? extends Throwable> type, Runnable runnable) {
        try {
            runnable.run();
        } catch (Throwable error) {
            if (type.isInstance(error)) {
                return;
            }
            throw error;
        }
        throw new AssertionError("expected " + type.getName());
    }

    private interface ServerTest {
        void run(HttpServer server, String url) throws Exception;
    }
}
