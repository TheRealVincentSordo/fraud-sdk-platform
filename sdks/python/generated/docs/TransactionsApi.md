# fraud_sdk_generated.TransactionsApi

All URIs are relative to *http://localhost:8000*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_transactions_create**](TransactionsApi.md#v1_transactions_create) | **POST** /api/v1/transactions | 
[**v1_transactions_list**](TransactionsApi.md#v1_transactions_list) | **GET** /api/v1/transactions | 
[**v1_transactions_partial_update**](TransactionsApi.md#v1_transactions_partial_update) | **PATCH** /api/v1/transactions/{id} | 
[**v1_transactions_retrieve**](TransactionsApi.md#v1_transactions_retrieve) | **GET** /api/v1/transactions/{id} | 


# **v1_transactions_create**
> Transaction v1_transactions_create(transaction)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.transaction import Transaction
from fraud_sdk_generated.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = fraud_sdk_generated.Configuration(
    host = "http://localhost:8000"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API key): bearerAuth
configuration = fraud_sdk_generated.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with fraud_sdk_generated.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = fraud_sdk_generated.TransactionsApi(api_client)
    transaction = fraud_sdk_generated.Transaction() # Transaction | 

    try:
        api_response = api_instance.v1_transactions_create(transaction)
        print("The response of TransactionsApi->v1_transactions_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionsApi->v1_transactions_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transaction** | [**Transaction**](Transaction.md)|  | 

### Return type

[**Transaction**](Transaction.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_transactions_list**
> PaginatedTransactionList v1_transactions_list(page=page)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.paginated_transaction_list import PaginatedTransactionList
from fraud_sdk_generated.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = fraud_sdk_generated.Configuration(
    host = "http://localhost:8000"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API key): bearerAuth
configuration = fraud_sdk_generated.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with fraud_sdk_generated.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = fraud_sdk_generated.TransactionsApi(api_client)
    page = 56 # int | A page number within the paginated result set. (optional)

    try:
        api_response = api_instance.v1_transactions_list(page=page)
        print("The response of TransactionsApi->v1_transactions_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionsApi->v1_transactions_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 

### Return type

[**PaginatedTransactionList**](PaginatedTransactionList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_transactions_partial_update**
> Transaction v1_transactions_partial_update(id, patched_transaction=patched_transaction)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.patched_transaction import PatchedTransaction
from fraud_sdk_generated.models.transaction import Transaction
from fraud_sdk_generated.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = fraud_sdk_generated.Configuration(
    host = "http://localhost:8000"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API key): bearerAuth
configuration = fraud_sdk_generated.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with fraud_sdk_generated.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = fraud_sdk_generated.TransactionsApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this transaction.
    patched_transaction = fraud_sdk_generated.PatchedTransaction() # PatchedTransaction |  (optional)

    try:
        api_response = api_instance.v1_transactions_partial_update(id, patched_transaction=patched_transaction)
        print("The response of TransactionsApi->v1_transactions_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionsApi->v1_transactions_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this transaction. | 
 **patched_transaction** | [**PatchedTransaction**](PatchedTransaction.md)|  | [optional] 

### Return type

[**Transaction**](Transaction.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_transactions_retrieve**
> Transaction v1_transactions_retrieve(id)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.transaction import Transaction
from fraud_sdk_generated.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to http://localhost:8000
# See configuration.py for a list of all supported configuration parameters.
configuration = fraud_sdk_generated.Configuration(
    host = "http://localhost:8000"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (API key): bearerAuth
configuration = fraud_sdk_generated.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with fraud_sdk_generated.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = fraud_sdk_generated.TransactionsApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this transaction.

    try:
        api_response = api_instance.v1_transactions_retrieve(id)
        print("The response of TransactionsApi->v1_transactions_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionsApi->v1_transactions_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this transaction. | 

### Return type

[**Transaction**](Transaction.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

