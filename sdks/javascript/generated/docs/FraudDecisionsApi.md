# FraudDecisionsApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1FraudDecisionsEvaluateCreate**](FraudDecisionsApi.md#v1frauddecisionsevaluatecreate) | **POST** /api/v1/fraud-decisions/evaluate |  |
| [**v1FraudDecisionsList**](FraudDecisionsApi.md#v1frauddecisionslist) | **GET** /api/v1/fraud-decisions |  |
| [**v1FraudDecisionsRetrieve**](FraudDecisionsApi.md#v1frauddecisionsretrieve) | **GET** /api/v1/fraud-decisions/{id} |  |



## v1FraudDecisionsEvaluateCreate

> FraudDecision v1FraudDecisionsEvaluateCreate(fraudEvaluation)



### Example

```ts
import {
  Configuration,
  FraudDecisionsApi,
} from '@fraud/sdk-generated';
import type { V1FraudDecisionsEvaluateCreateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FraudDecisionsApi(config);

  const body = {
    // FraudEvaluation
    fraudEvaluation: ...,
  } satisfies V1FraudDecisionsEvaluateCreateRequest;

  try {
    const data = await api.v1FraudDecisionsEvaluateCreate(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **fraudEvaluation** | [FraudEvaluation](FraudEvaluation.md) |  | |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **201** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## v1FraudDecisionsList

> PaginatedFraudDecisionList v1FraudDecisionsList(page)



### Example

```ts
import {
  Configuration,
  FraudDecisionsApi,
} from '@fraud/sdk-generated';
import type { V1FraudDecisionsListRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FraudDecisionsApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies V1FraudDecisionsListRequest;

  try {
    const data = await api.v1FraudDecisionsList(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **page** | `number` | A page number within the paginated result set. | [Optional] [Defaults to `undefined`] |

### Return type

[**PaginatedFraudDecisionList**](PaginatedFraudDecisionList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## v1FraudDecisionsRetrieve

> FraudDecision v1FraudDecisionsRetrieve(id)



### Example

```ts
import {
  Configuration,
  FraudDecisionsApi,
} from '@fraud/sdk-generated';
import type { V1FraudDecisionsRetrieveRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new FraudDecisionsApi(config);

  const body = {
    // string | A UUID string identifying this fraud decision.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
  } satisfies V1FraudDecisionsRetrieveRequest;

  try {
    const data = await api.v1FraudDecisionsRetrieve(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **id** | `string` | A UUID string identifying this fraud decision. | [Defaults to `undefined`] |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

