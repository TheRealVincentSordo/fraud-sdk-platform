<?php

declare(strict_types=1);

namespace Fraud;

final class FraudApiError extends \RuntimeException
{
    private readonly string $apiCode;

    public function __construct(
        public readonly int $statusCode,
        string $code,
        string $message,
        public readonly array $details = [],
        public readonly ?string $requestId = null
    ) {
        $this->apiCode = $code;
        parent::__construct($message);
    }

    public function __get(string $name): mixed
    {
        if ($name === 'code') {
            return $this->apiCode;
        }

        trigger_error('Undefined property: ' . self::class . '::$' . $name, E_USER_NOTICE);
        return null;
    }

    public function apiCode(): string
    {
        return $this->apiCode;
    }
}
