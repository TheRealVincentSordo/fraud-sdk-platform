package com.example.fraud;

import java.util.Map;

public class FraudApiError extends RuntimeException {
    public final int statusCode;
    public final String code;
    public final Map<String, Object> details;
    public final String requestId;

    public FraudApiError(int statusCode, String code, String message, Map<String, Object> details, String requestId) {
        super(message);
        this.statusCode = statusCode;
        this.code = code;
        this.details = details;
        this.requestId = requestId;
    }
}
