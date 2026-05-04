# V1Api

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1FraudDecisionsCreate**](V1Api.md#v1frauddecisionscreate) | **POST** /api/v1/fraud-decisions |  |
| [**v1FraudDecisionsPartialUpdate**](V1Api.md#v1frauddecisionspartialupdate) | **PATCH** /api/v1/fraud-decisions/{id} |  |



## v1FraudDecisionsCreate

> FraudDecision v1FraudDecisionsCreate(fraudDecision)



### Example

```ts
import {
  Configuration,
  V1Api,
} from '@fraud/sdk-generated';
import type { V1FraudDecisionsCreateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new V1Api(config);

  const body = {
    // FraudDecision
    fraudDecision: ...,
  } satisfies V1FraudDecisionsCreateRequest;

  try {
    const data = await api.v1FraudDecisionsCreate(body);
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
| **fraudDecision** | [FraudDecision](FraudDecision.md) |  | |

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


## v1FraudDecisionsPartialUpdate

> FraudDecision v1FraudDecisionsPartialUpdate(id, patchedFraudDecision)



### Example

```ts
import {
  Configuration,
  V1Api,
} from '@fraud/sdk-generated';
import type { V1FraudDecisionsPartialUpdateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new V1Api(config);

  const body = {
    // string | A UUID string identifying this fraud decision.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
    // PatchedFraudDecision (optional)
    patchedFraudDecision: ...,
  } satisfies V1FraudDecisionsPartialUpdateRequest;

  try {
    const data = await api.v1FraudDecisionsPartialUpdate(body);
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
| **patchedFraudDecision** | [PatchedFraudDecision](PatchedFraudDecision.md) |  | [Optional] |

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
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

