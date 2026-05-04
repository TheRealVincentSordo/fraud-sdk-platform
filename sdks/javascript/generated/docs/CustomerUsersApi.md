# CustomerUsersApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1CustomerUsersCreate**](CustomerUsersApi.md#v1customeruserscreate) | **POST** /api/v1/customer-users |  |
| [**v1CustomerUsersList**](CustomerUsersApi.md#v1customeruserslist) | **GET** /api/v1/customer-users |  |
| [**v1CustomerUsersPartialUpdate**](CustomerUsersApi.md#v1customeruserspartialupdate) | **PATCH** /api/v1/customer-users/{id} |  |
| [**v1CustomerUsersRetrieve**](CustomerUsersApi.md#v1customerusersretrieve) | **GET** /api/v1/customer-users/{id} |  |



## v1CustomerUsersCreate

> CustomerUser v1CustomerUsersCreate(customerUser)



### Example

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

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **customerUser** | [CustomerUser](CustomerUser.md) |  | |

### Return type

[**CustomerUser**](CustomerUser.md)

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


## v1CustomerUsersList

> PaginatedCustomerUserList v1CustomerUsersList(page)



### Example

```ts
import {
  Configuration,
  CustomerUsersApi,
} from '@fraud/sdk-generated';
import type { V1CustomerUsersListRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomerUsersApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies V1CustomerUsersListRequest;

  try {
    const data = await api.v1CustomerUsersList(body);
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

[**PaginatedCustomerUserList**](PaginatedCustomerUserList.md)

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


## v1CustomerUsersPartialUpdate

> CustomerUser v1CustomerUsersPartialUpdate(id, patchedCustomerUser)



### Example

```ts
import {
  Configuration,
  CustomerUsersApi,
} from '@fraud/sdk-generated';
import type { V1CustomerUsersPartialUpdateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomerUsersApi(config);

  const body = {
    // string | A UUID string identifying this customer user.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
    // PatchedCustomerUser (optional)
    patchedCustomerUser: ...,
  } satisfies V1CustomerUsersPartialUpdateRequest;

  try {
    const data = await api.v1CustomerUsersPartialUpdate(body);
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
| **id** | `string` | A UUID string identifying this customer user. | [Defaults to `undefined`] |
| **patchedCustomerUser** | [PatchedCustomerUser](PatchedCustomerUser.md) |  | [Optional] |

### Return type

[**CustomerUser**](CustomerUser.md)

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


## v1CustomerUsersRetrieve

> CustomerUser v1CustomerUsersRetrieve(id)



### Example

```ts
import {
  Configuration,
  CustomerUsersApi,
} from '@fraud/sdk-generated';
import type { V1CustomerUsersRetrieveRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new CustomerUsersApi(config);

  const body = {
    // string | A UUID string identifying this customer user.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
  } satisfies V1CustomerUsersRetrieveRequest;

  try {
    const data = await api.v1CustomerUsersRetrieve(body);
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
| **id** | `string` | A UUID string identifying this customer user. | [Defaults to `undefined`] |

### Return type

[**CustomerUser**](CustomerUser.md)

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

