# @fraud/sdk-generated@1.0.0

A TypeScript SDK client for the localhost API.

## Usage

First, install the SDK from npm.

```bash
npm install @fraud/sdk-generated --save
```

Next, try it out.


```ts
import {
  Configuration,
  CustomerUsersApi,
} from '@fraud/sdk-generated';
import type { V1CustomerUsersCreateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomerUsersApi(config);

  const body = {
    // CustomerUser
    customerUser: ...,
  } satisfies V1CustomerUsersCreateRequest;

  try {
    const data = await api.v1CustomerUsersCreate(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```


## Documentation

### API Endpoints

All URIs are relative to *http://localhost:8000*

| Class | Method | HTTP request | Description
| ----- | ------ | ------------ | -------------
*CustomerUsersApi* | [**v1CustomerUsersCreate**](docs/CustomerUsersApi.md#v1customeruserscreate) | **POST** /api/v1/customer-users | 
*CustomerUsersApi* | [**v1CustomerUsersList**](docs/CustomerUsersApi.md#v1customeruserslist) | **GET** /api/v1/customer-users | 
*CustomerUsersApi* | [**v1CustomerUsersPartialUpdate**](docs/CustomerUsersApi.md#v1customeruserspartialupdate) | **PATCH** /api/v1/customer-users/{id} | 
*CustomerUsersApi* | [**v1CustomerUsersRetrieve**](docs/CustomerUsersApi.md#v1customerusersretrieve) | **GET** /api/v1/customer-users/{id} | 
*CustomersApi* | [**v1CustomersCreate**](docs/CustomersApi.md#v1customerscreate) | **POST** /api/v1/customers | 
*CustomersApi* | [**v1CustomersList**](docs/CustomersApi.md#v1customerslist) | **GET** /api/v1/customers | 
*CustomersApi* | [**v1CustomersPartialUpdate**](docs/CustomersApi.md#v1customerspartialupdate) | **PATCH** /api/v1/customers/{id} | 
*CustomersApi* | [**v1CustomersRetrieve**](docs/CustomersApi.md#v1customersretrieve) | **GET** /api/v1/customers/{id} | 
*FraudDecisionsApi* | [**v1FraudDecisionsEvaluateCreate**](docs/FraudDecisionsApi.md#v1frauddecisionsevaluatecreate) | **POST** /api/v1/fraud-decisions/evaluate | 
*FraudDecisionsApi* | [**v1FraudDecisionsList**](docs/FraudDecisionsApi.md#v1frauddecisionslist) | **GET** /api/v1/fraud-decisions | 
*FraudDecisionsApi* | [**v1FraudDecisionsRetrieve**](docs/FraudDecisionsApi.md#v1frauddecisionsretrieve) | **GET** /api/v1/fraud-decisions/{id} | 
*RiskRulesApi* | [**v1RiskRulesCreate**](docs/RiskRulesApi.md#v1riskrulescreate) | **POST** /api/v1/risk-rules | 
*RiskRulesApi* | [**v1RiskRulesList**](docs/RiskRulesApi.md#v1riskruleslist) | **GET** /api/v1/risk-rules | 
*RiskRulesApi* | [**v1RiskRulesPartialUpdate**](docs/RiskRulesApi.md#v1riskrulespartialupdate) | **PATCH** /api/v1/risk-rules/{id} | 
*RiskRulesApi* | [**v1RiskRulesRetrieve**](docs/RiskRulesApi.md#v1riskrulesretrieve) | **GET** /api/v1/risk-rules/{id} | 
*TransactionsApi* | [**v1TransactionsCreate**](docs/TransactionsApi.md#v1transactionscreate) | **POST** /api/v1/transactions | 
*TransactionsApi* | [**v1TransactionsList**](docs/TransactionsApi.md#v1transactionslist) | **GET** /api/v1/transactions | 
*TransactionsApi* | [**v1TransactionsPartialUpdate**](docs/TransactionsApi.md#v1transactionspartialupdate) | **PATCH** /api/v1/transactions/{id} | 
*TransactionsApi* | [**v1TransactionsRetrieve**](docs/TransactionsApi.md#v1transactionsretrieve) | **GET** /api/v1/transactions/{id} | 
*V1Api* | [**v1FraudDecisionsCreate**](docs/V1Api.md#v1frauddecisionscreate) | **POST** /api/v1/fraud-decisions | 
*V1Api* | [**v1FraudDecisionsPartialUpdate**](docs/V1Api.md#v1frauddecisionspartialupdate) | **PATCH** /api/v1/fraud-decisions/{id} | 


### Models

- [Customer](docs/Customer.md)
- [CustomerUser](docs/CustomerUser.md)
- [DecisionEnum](docs/DecisionEnum.md)
- [ErrorEnvelope](docs/ErrorEnvelope.md)
- [ErrorEnvelopeError](docs/ErrorEnvelopeError.md)
- [FraudDecision](docs/FraudDecision.md)
- [FraudEvaluation](docs/FraudEvaluation.md)
- [PaginatedCustomerList](docs/PaginatedCustomerList.md)
- [PaginatedCustomerUserList](docs/PaginatedCustomerUserList.md)
- [PaginatedFraudDecisionList](docs/PaginatedFraudDecisionList.md)
- [PaginatedRiskRuleList](docs/PaginatedRiskRuleList.md)
- [PaginatedTransactionList](docs/PaginatedTransactionList.md)
- [PatchedCustomer](docs/PatchedCustomer.md)
- [PatchedCustomerUser](docs/PatchedCustomerUser.md)
- [PatchedFraudDecision](docs/PatchedFraudDecision.md)
- [PatchedRiskRule](docs/PatchedRiskRule.md)
- [PatchedTransaction](docs/PatchedTransaction.md)
- [RiskRule](docs/RiskRule.md)
- [RuleTypeEnum](docs/RuleTypeEnum.md)
- [StatusEnum](docs/StatusEnum.md)
- [Transaction](docs/Transaction.md)

### Authorization


Authentication schemes defined for the API:
<a id="bearerAuth"></a>
#### bearerAuth


- **Type**: HTTP Bearer Token authentication (API key)

## About

This TypeScript SDK client supports the [Fetch API](https://fetch.spec.whatwg.org/)
and is automatically generated by the
[OpenAPI Generator](https://openapi-generator.tech) project:

- API version: `1.0.0`
- Package version: `1.0.0`
- Generator version: `7.22.0`
- Build package: `org.openapitools.codegen.languages.TypeScriptFetchClientCodegen`

The generated npm module supports the following:

- Environments
  * Node.js
  * Webpack
  * Browserify
- Language levels
  * ES5 - you must have a Promises/A+ library installed
  * ES6
- Module systems
  * CommonJS
  * ES6 module system


## Development

### Building

To build the TypeScript source code, you need to have Node.js and npm installed.
After cloning the repository, navigate to the project directory and run:

```bash
npm install
npm run build
```

### Publishing

Once you've built the package, you can publish it to npm:

```bash
npm publish
```

## License

[]()
