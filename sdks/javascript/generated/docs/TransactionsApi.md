# TransactionsApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1TransactionsCreate**](TransactionsApi.md#v1transactionscreate) | **POST** /api/v1/transactions |  |
| [**v1TransactionsList**](TransactionsApi.md#v1transactionslist) | **GET** /api/v1/transactions |  |
| [**v1TransactionsPartialUpdate**](TransactionsApi.md#v1transactionspartialupdate) | **PATCH** /api/v1/transactions/{id} |  |
| [**v1TransactionsRetrieve**](TransactionsApi.md#v1transactionsretrieve) | **GET** /api/v1/transactions/{id} |  |



## v1TransactionsCreate

> Transaction v1TransactionsCreate(transaction)



### Example

```ts
import {
  Configuration,
  TransactionsApi,
} from '@fraud/sdk-generated';
import type { V1TransactionsCreateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new TransactionsApi(config);

  const body = {
    // Transaction
    transaction: ...,
  } satisfies V1TransactionsCreateRequest;

  try {
    const data = await api.v1TransactionsCreate(body);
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
| **transaction** | [Transaction](Transaction.md) |  | |

### Return type

[**Transaction**](Transaction.md)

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


## v1TransactionsList

> PaginatedTransactionList v1TransactionsList(page)



### Example

```ts
import {
  Configuration,
  TransactionsApi,
} from '@fraud/sdk-generated';
import type { V1TransactionsListRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new TransactionsApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies V1TransactionsListRequest;

  try {
    const data = await api.v1TransactionsList(body);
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

[**PaginatedTransactionList**](PaginatedTransactionList.md)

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


## v1TransactionsPartialUpdate

> Transaction v1TransactionsPartialUpdate(id, patchedTransaction)



### Example

```ts
import {
  Configuration,
  TransactionsApi,
} from '@fraud/sdk-generated';
import type { V1TransactionsPartialUpdateRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new TransactionsApi(config);

  const body = {
    // string | A UUID string identifying this transaction.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
    // PatchedTransaction (optional)
    patchedTransaction: ...,
  } satisfies V1TransactionsPartialUpdateRequest;

  try {
    const data = await api.v1TransactionsPartialUpdate(body);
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
| **id** | `string` | A UUID string identifying this transaction. | [Defaults to `undefined`] |
| **patchedTransaction** | [PatchedTransaction](PatchedTransaction.md) |  | [Optional] |

### Return type

[**Transaction**](Transaction.md)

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


## v1TransactionsRetrieve

> Transaction v1TransactionsRetrieve(id)



### Example

```ts
import {
  Configuration,
  TransactionsApi,
} from '@fraud/sdk-generated';
import type { V1TransactionsRetrieveRequest } from '@fraud/sdk-generated';

async function example() {
  console.log("🚀 Testing @fraud/sdk-generated SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: bearerAuth
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new TransactionsApi(config);

  const body = {
    // string | A UUID string identifying this transaction.
    id: 38400000-8cf0-11bd-b23e-10b96e4ef00d,
  } satisfies V1TransactionsRetrieveRequest;

  try {
    const data = await api.v1TransactionsRetrieve(body);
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
| **id** | `string` | A UUID string identifying this transaction. | [Defaults to `undefined`] |

### Return type

[**Transaction**](Transaction.md)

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

