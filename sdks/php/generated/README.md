# OpenAPIClient-php

Contract-first fraud detection API for generated SDK examples.


## Installation & Usage

### Requirements

PHP 8.1 and later.

### Composer

To install the bindings via [Composer](https://getcomposer.org/), add the following to `composer.json`:

```json
{
  "repositories": [
    {
      "type": "vcs",
      "url": "https://github.com/GIT_USER_ID/GIT_REPO_ID.git"
    }
  ],
  "require": {
    "GIT_USER_ID/GIT_REPO_ID": "*@dev"
  }
}
```

Then run `composer install`

### Manual Installation

Download the files and include `autoload.php`:

```php
<?php
require_once('/path/to/OpenAPIClient-php/vendor/autoload.php');
```

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');



// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomerUsersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$customer_user = new \FraudGenerated\Model\CustomerUser(); // \FraudGenerated\Model\CustomerUser

try {
    $result = $apiInstance->v1CustomerUsersCreate($customer_user);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomerUsersApi->v1CustomerUsersCreate: ', $e->getMessage(), PHP_EOL;
}

```

## API Endpoints

All URIs are relative to *http://localhost:8000*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*CustomerUsersApi* | [**v1CustomerUsersCreate**](docs/Api/CustomerUsersApi.md#v1customeruserscreate) | **POST** /api/v1/customer-users | 
*CustomerUsersApi* | [**v1CustomerUsersList**](docs/Api/CustomerUsersApi.md#v1customeruserslist) | **GET** /api/v1/customer-users | 
*CustomerUsersApi* | [**v1CustomerUsersPartialUpdate**](docs/Api/CustomerUsersApi.md#v1customeruserspartialupdate) | **PATCH** /api/v1/customer-users/{id} | 
*CustomerUsersApi* | [**v1CustomerUsersRetrieve**](docs/Api/CustomerUsersApi.md#v1customerusersretrieve) | **GET** /api/v1/customer-users/{id} | 
*CustomersApi* | [**v1CustomersCreate**](docs/Api/CustomersApi.md#v1customerscreate) | **POST** /api/v1/customers | 
*CustomersApi* | [**v1CustomersList**](docs/Api/CustomersApi.md#v1customerslist) | **GET** /api/v1/customers | 
*CustomersApi* | [**v1CustomersPartialUpdate**](docs/Api/CustomersApi.md#v1customerspartialupdate) | **PATCH** /api/v1/customers/{id} | 
*CustomersApi* | [**v1CustomersRetrieve**](docs/Api/CustomersApi.md#v1customersretrieve) | **GET** /api/v1/customers/{id} | 
*FraudDecisionsApi* | [**v1FraudDecisionsEvaluateCreate**](docs/Api/FraudDecisionsApi.md#v1frauddecisionsevaluatecreate) | **POST** /api/v1/fraud-decisions/evaluate | 
*FraudDecisionsApi* | [**v1FraudDecisionsList**](docs/Api/FraudDecisionsApi.md#v1frauddecisionslist) | **GET** /api/v1/fraud-decisions | 
*FraudDecisionsApi* | [**v1FraudDecisionsRetrieve**](docs/Api/FraudDecisionsApi.md#v1frauddecisionsretrieve) | **GET** /api/v1/fraud-decisions/{id} | 
*RiskRulesApi* | [**v1RiskRulesCreate**](docs/Api/RiskRulesApi.md#v1riskrulescreate) | **POST** /api/v1/risk-rules | 
*RiskRulesApi* | [**v1RiskRulesList**](docs/Api/RiskRulesApi.md#v1riskruleslist) | **GET** /api/v1/risk-rules | 
*RiskRulesApi* | [**v1RiskRulesPartialUpdate**](docs/Api/RiskRulesApi.md#v1riskrulespartialupdate) | **PATCH** /api/v1/risk-rules/{id} | 
*RiskRulesApi* | [**v1RiskRulesRetrieve**](docs/Api/RiskRulesApi.md#v1riskrulesretrieve) | **GET** /api/v1/risk-rules/{id} | 
*TransactionsApi* | [**v1TransactionsCreate**](docs/Api/TransactionsApi.md#v1transactionscreate) | **POST** /api/v1/transactions | 
*TransactionsApi* | [**v1TransactionsList**](docs/Api/TransactionsApi.md#v1transactionslist) | **GET** /api/v1/transactions | 
*TransactionsApi* | [**v1TransactionsPartialUpdate**](docs/Api/TransactionsApi.md#v1transactionspartialupdate) | **PATCH** /api/v1/transactions/{id} | 
*TransactionsApi* | [**v1TransactionsRetrieve**](docs/Api/TransactionsApi.md#v1transactionsretrieve) | **GET** /api/v1/transactions/{id} | 
*V1Api* | [**v1FraudDecisionsCreate**](docs/Api/V1Api.md#v1frauddecisionscreate) | **POST** /api/v1/fraud-decisions | 
*V1Api* | [**v1FraudDecisionsPartialUpdate**](docs/Api/V1Api.md#v1frauddecisionspartialupdate) | **PATCH** /api/v1/fraud-decisions/{id} | 

## Models

- [Customer](docs/Model/Customer.md)
- [CustomerUser](docs/Model/CustomerUser.md)
- [DecisionEnum](docs/Model/DecisionEnum.md)
- [ErrorEnvelope](docs/Model/ErrorEnvelope.md)
- [ErrorEnvelopeError](docs/Model/ErrorEnvelopeError.md)
- [FraudDecision](docs/Model/FraudDecision.md)
- [FraudEvaluation](docs/Model/FraudEvaluation.md)
- [PaginatedCustomerList](docs/Model/PaginatedCustomerList.md)
- [PaginatedCustomerUserList](docs/Model/PaginatedCustomerUserList.md)
- [PaginatedFraudDecisionList](docs/Model/PaginatedFraudDecisionList.md)
- [PaginatedRiskRuleList](docs/Model/PaginatedRiskRuleList.md)
- [PaginatedTransactionList](docs/Model/PaginatedTransactionList.md)
- [PatchedCustomer](docs/Model/PatchedCustomer.md)
- [PatchedCustomerUser](docs/Model/PatchedCustomerUser.md)
- [PatchedFraudDecision](docs/Model/PatchedFraudDecision.md)
- [PatchedRiskRule](docs/Model/PatchedRiskRule.md)
- [PatchedTransaction](docs/Model/PatchedTransaction.md)
- [RiskRule](docs/Model/RiskRule.md)
- [RuleTypeEnum](docs/Model/RuleTypeEnum.md)
- [StatusEnum](docs/Model/StatusEnum.md)
- [Transaction](docs/Model/Transaction.md)

## Authorization

Authentication schemes defined for the API:
### bearerAuth

- **Type**: Bearer authentication (API key)

## Tests

To run the tests, use:

```bash
composer install
vendor/bin/phpunit
```

## Author



## About this package

This PHP package is automatically generated by the [OpenAPI Generator](https://openapi-generator.tech) project:

- API version: `1.0.0`
    - Generator version: `7.22.0`
- Build package: `org.openapitools.codegen.languages.PhpClientCodegen`
