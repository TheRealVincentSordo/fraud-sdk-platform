# CustomersApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1CustomersCreate**](CustomersApi.md#v1customerscreate) | **POST** /api/v1/customers |  |
| [**v1CustomersList**](CustomersApi.md#v1customerslist) | **GET** /api/v1/customers |  |
| [**v1CustomersPartialUpdate**](CustomersApi.md#v1customerspartialupdate) | **PATCH** /api/v1/customers/{id} |  |
| [**v1CustomersRetrieve**](CustomersApi.md#v1customersretrieve) | **GET** /api/v1/customers/{id} |  |



## v1CustomersCreate

> Customer v1CustomersCreate(customer)



### Example

```ts
import {
  Configuration,
  CustomersApi,
} from '@fraud/sdk-generated';
import type { V1CustomersCreateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomersApi(config);

  const body = {
    // Customer
    customer: ...,
  } satisfies V1CustomersCreateRequest;

  try {
    const data = await api.v1CustomersCreate(body);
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
| **customer** | [Customer](Customer.md) |  | |

### Return type

[**Customer**](Customer.md)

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


## v1CustomersList

> PaginatedCustomerList v1CustomersList(page)



### Example

```ts
import {
  Configuration,
  CustomersApi,
} from '@fraud/sdk-generated';
import type { V1CustomersListRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomersApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies V1CustomersListRequest;

  try {
    const data = await api.v1CustomersList(body);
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

[**PaginatedCustomerList**](PaginatedCustomerList.md)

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


## v1CustomersPartialUpdate

> Customer v1CustomersPartialUpdate(id, patchedCustomer)



### Example

```ts
import {
  Configuration,
  CustomersApi,
} from '@fraud/sdk-generated';
import type { V1CustomersPartialUpdateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomersApi(config);

  const body = {
    // string | A UUID string identifying this customer.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
    // PatchedCustomer (optional)
    patchedCustomer: ...,
  } satisfies V1CustomersPartialUpdateRequest;

  try {
    const data = await api.v1CustomersPartialUpdate(body);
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
| **id** | `string` | A UUID string identifying this customer. | [Defaults to `undefined`] |
| **patchedCustomer** | [PatchedCustomer](PatchedCustomer.md) |  | [Optional] |

### Return type

[**Customer**](Customer.md)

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


## v1CustomersRetrieve

> Customer v1CustomersRetrieve(id)



### Example

```ts
import {
  Configuration,
  CustomersApi,
} from '@fraud/sdk-generated';
import type { V1CustomersRetrieveRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomersApi(config);

  const body = {
    // string | A UUID string identifying this customer.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
  } satisfies V1CustomersRetrieveRequest;

  try {
    const data = await api.v1CustomersRetrieve(body);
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
| **id** | `string` | A UUID string identifying this customer. | [Defaults to `undefined`] |

### Return type

[**Customer**](Customer.md)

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

