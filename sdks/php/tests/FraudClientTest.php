<?php

declare(strict_types=1);

namespace Fraud\Tests;

use Fraud\FraudApiError;
use Fraud\FraudClient;
use PHPUnit\Framework\TestCase;

final class FraudClientTest extends TestCase
{
    public function testAddsAuthorizationHeader(): void
    {
        $seen = null;
        $client = $this->client(function ($method, $url, $headers) use (&$seen) {
            $seen = $headers;
            return ['status' => 201, 'body' => ['id' => 'cust_1'], 'headers' => []];
        });

        $client->createCustomer(['external_id' => 'cust_1']);

        self::assertSame('Bearer secret', $seen['Authorization']);
    }

    public function testRetries503ThenSucceeds(): void
    {
        $calls = 0;
        $client = $this->client(function () use (&$calls) {
            $calls++;
            return $calls === 1
                ? ['status' => 503, 'body' => [], 'headers' => []]
                : ['status' => 201, 'body' => ['id' => 'cust_1'], 'headers' => []];
        }, 2);

        $client->createCustomer(['external_id' => 'cust_1']);

        self::assertSame(2, $calls);
    }

    public function testDoesNotRetry400(): void
    {
        $calls = 0;
        $client = $this->client(function () use (&$calls) {
            $calls++;
            return ['status' => 400, 'body' => ['error' => ['code' => 'validation_error', 'message' => 'bad', 'details' => []]], 'headers' => []];
        }, 2);

        $this->expectException(FraudApiError::class);
        try {
            $client->createCustomer([]);
        } finally {
            self::assertSame(1, $calls);
        }
    }

    public function testAddsIdempotencyKeyForPost(): void
    {
        $seen = null;
        $client = $this->client(function ($method, $url, $headers) use (&$seen) {
            $seen = $headers;
            return ['status' => 201, 'body' => ['id' => 'cust_1'], 'headers' => []];
        });

        $client->createCustomer(['external_id' => 'cust_1']);

        self::assertNotEmpty($seen['Idempotency-Key']);
    }

    public function testNormalizesApiError(): void
    {
        $client = $this->client(fn () => [
            'status' => 422,
            'body' => ['error' => ['code' => 'validation_error', 'message' => 'Invalid', 'details' => ['field' => 'external_id']], 'request_id' => 'req_1'],
            'headers' => [],
        ]);

        try {
            $client->createCustomer([]);
            self::fail('Expected FraudApiError');
        } catch (FraudApiError $error) {
            self::assertSame(422, $error->statusCode);
            self::assertSame('validation_error', $error->code);
            self::assertSame('req_1', $error->requestId);
        }
    }

    private function client(callable $handler, int $retries = 0): FraudClient
    {
        return new FraudClient('secret', 'http://example.test', 5, $retries, $handler, fn () => null);
    }
}
