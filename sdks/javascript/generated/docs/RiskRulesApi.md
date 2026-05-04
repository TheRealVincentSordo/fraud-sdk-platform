# RiskRulesApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1RiskRulesCreate**](RiskRulesApi.md#v1riskrulescreate) | **POST** /api/v1/risk-rules |  |
| [**v1RiskRulesList**](RiskRulesApi.md#v1riskruleslist) | **GET** /api/v1/risk-rules |  |
| [**v1RiskRulesPartialUpdate**](RiskRulesApi.md#v1riskrulespartialupdate) | **PATCH** /api/v1/risk-rules/{id} |  |
| [**v1RiskRulesRetrieve**](RiskRulesApi.md#v1riskrulesretrieve) | **GET** /api/v1/risk-rules/{id} |  |



## v1RiskRulesCreate

> RiskRule v1RiskRulesCreate(riskRule)



### Example

```ts
import {
  Configuration,
  RiskRulesApi,
} from '@fraud/sdk-generated';
import type { V1RiskRulesCreateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new RiskRulesApi(config);

  const body = {
    // RiskRule
    riskRule: ...,
  } satisfies V1RiskRulesCreateRequest;

  try {
    const data = await api.v1RiskRulesCreate(body);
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
| **riskRule** | [RiskRule](RiskRule.md) |  | |

### Return type

[**RiskRule**](RiskRule.md)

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


## v1RiskRulesList

> PaginatedRiskRuleList v1RiskRulesList(page)



### Example

```ts
import {
  Configuration,
  RiskRulesApi,
} from '@fraud/sdk-generated';
import type { V1RiskRulesListRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new RiskRulesApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies V1RiskRulesListRequest;

  try {
    const data = await api.v1RiskRulesList(body);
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

[**PaginatedRiskRuleList**](PaginatedRiskRuleList.md)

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


## v1RiskRulesPartialUpdate

> RiskRule v1RiskRulesPartialUpdate(id, patchedRiskRule)



### Example

```ts
import {
  Configuration,
  RiskRulesApi,
} from '@fraud/sdk-generated';
import type { V1RiskRulesPartialUpdateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new RiskRulesApi(config);

  const body = {
    // string | A UUID string identifying this risk rule.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
    // PatchedRiskRule (optional)
    patchedRiskRule: ...,
  } satisfies V1RiskRulesPartialUpdateRequest;

  try {
    const data = await api.v1RiskRulesPartialUpdate(body);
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
| **id** | `string` | A UUID string identifying this risk rule. | [Defaults to `undefined`] |
| **patchedRiskRule** | [PatchedRiskRule](PatchedRiskRule.md) |  | [Optional] |

### Return type

[**RiskRule**](RiskRule.md)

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


## v1RiskRulesRetrieve

> RiskRule v1RiskRulesRetrieve(id)



### Example

```ts
import {
  Configuration,
  RiskRulesApi,
} from '@fraud/sdk-generated';
import type { V1RiskRulesRetrieveRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new RiskRulesApi(config);

  const body = {
    // string | A UUID string identifying this risk rule.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
  } satisfies V1RiskRulesRetrieveRequest;

  try {
    const data = await api.v1RiskRulesRetrieve(body);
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
| **id** | `string` | A UUID string identifying this risk rule. | [Defaults to `undefined`] |

### Return type

[**RiskRule**](RiskRule.md)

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

