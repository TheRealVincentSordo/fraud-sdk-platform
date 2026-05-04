<?php

declare(strict_types=1);

namespace Fraud;

final class FraudClient
{
    private const RETRYABLE_STATUS = [408, 429, 500, 502, 503, 504];

    public function __construct(
        private readonly string $apiKey,
        private readonly string $baseUrl,
        private readonly int $timeoutSeconds = 5,
        private readonly int $maxRetries = 3,
        private $httpHandler = null,
        private $sleepHandler = null
    ) {
    }

    public function createCustomer(array $payload, ?string $idempotencyKey = null): array
    {
        return $this->request('POST', '/api/v1/customers', $payload, $idempotencyKey);
    }

    public function createTransaction(array $payload, ?string $idempotencyKey = null): array
    {
        return $this->request('POST', '/api/v1/transactions', $payload, $idempotencyKey);
    }

    public function evaluateFraud(array $payload, ?string $idempotencyKey = null): array
    {
        return $this->request('POST', '/api/v1/fraud-decisions/evaluate', $payload, $idempotencyKey);
    }

    public function listRiskRules(): array
    {
        return $this->request('GET', '/api/v1/risk-rules');
    }

    public function request(string $method, string $path, ?array $payload = null, ?string $idempotencyKey = null): array
    {
        $headers = [
            'Authorization' => 'Bearer ' . $this->apiKey,
            'Accept' => 'application/json',
        ];
        if ($payload !== null) {
            $headers['Content-Type'] = 'application/json';
        }
        if ($method === 'POST') {
            $headers['Idempotency-Key'] = $idempotencyKey ?: $this->uuid();
        }

        $lastError = null;
        for ($attempt = 0; $attempt <= $this->maxRetries; $attempt++) {
            try {
                $response = $this->send($method, $path, $headers, $payload);
                if ($response['status'] >= 200 && $response['status'] < 300) {
                    return $response['body'];
                }
                if (!in_array($response['status'], self::RETRYABLE_STATUS, true) || $attempt === $this->maxRetries) {
                    throw $this->normalizeError($response);
                }
            } catch (\RuntimeException $error) {
                $lastError = $error;
                if ($error instanceof FraudApiError || $attempt === $this->maxRetries) {
                    throw $error;
                }
            }
            $this->sleep((100 * (2 ** $attempt)) + random_int(0, 25));
        }
        throw $lastError;
    }

    private function send(string $method, string $path, array $headers, ?array $payload): array
    {
        if ($this->httpHandler !== null) {
            return ($this->httpHandler)($method, rtrim($this->baseUrl, '/') . $path, $headers, $payload);
        }

        $headerLines = [];
        foreach ($headers as $name => $value) {
            $headerLines[] = $name . ': ' . $value;
        }
        $context = stream_context_create([
            'http' => [
                'method' => $method,
                'header' => implode("\r\n", $headerLines),
                'content' => $payload === null ? '' : json_encode($payload, JSON_THROW_ON_ERROR),
                'timeout' => $this->timeoutSeconds,
                'ignore_errors' => true,
            ],
        ]);
        $raw = file_get_contents(rtrim($this->baseUrl, '/') . $path, false, $context);
        $status = 0;
        foreach ($http_response_header ?? [] as $line) {
            if (preg_match('/^HTTP\/\S+\s+(\d+)/', $line, $matches)) {
                $status = (int) $matches[1];
                break;
            }
        }
        return ['status' => $status, 'body' => json_decode($raw ?: '{}', true, 512, JSON_THROW_ON_ERROR), 'headers' => []];
    }

    private function normalizeError(array $response): FraudApiError
    {
        $body = $response['body'];
        $error = $body['error'] ?? [];
        return new FraudApiError(
            $response['status'],
            $error['code'] ?? 'api_error',
            $error['message'] ?? 'Request failed',
            $error['details'] ?? [],
            $body['request_id'] ?? null
        );
    }

    private function sleep(int $milliseconds): void
    {
        if ($this->sleepHandler !== null) {
            ($this->sleepHandler)($milliseconds);
            return;
        }
        usleep($milliseconds * 1000);
    }

    private function uuid(): string
    {
        $bytes = random_bytes(16);
        $bytes[6] = chr((ord($bytes[6]) & 0x0f) | 0x40);
        $bytes[8] = chr((ord($bytes[8]) & 0x3f) | 0x80);
        return vsprintf('%s%s-%s-%s-%s-%s%s%s', str_split(bin2hex($bytes), 4));
    }
}
