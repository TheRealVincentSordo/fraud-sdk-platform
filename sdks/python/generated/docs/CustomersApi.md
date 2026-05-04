# fraud_sdk_generated.CustomersApi

All URIs are relative to *http://localhost:8000*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_customers_create**](CustomersApi.md#v1_customers_create) | **POST** /api/v1/customers | 
[**v1_customers_list**](CustomersApi.md#v1_customers_list) | **GET** /api/v1/customers | 
[**v1_customers_partial_update**](CustomersApi.md#v1_customers_partial_update) | **PATCH** /api/v1/customers/{id} | 
[**v1_customers_retrieve**](CustomersApi.md#v1_customers_retrieve) | **GET** /api/v1/customers/{id} | 


# **v1_customers_create**
> Customer v1_customers_create(customer)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.customer import Customer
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
    api_instance = fraud_sdk_generated.CustomersApi(api_client)
    customer = fraud_sdk_generated.Customer() # Customer | 

    try:
        api_response = api_instance.v1_customers_create(customer)
        print("The response of CustomersApi->v1_customers_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->v1_customers_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **customer** | [**Customer**](Customer.md)|  | 

### Return type

[**Customer**](Customer.md)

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

# **v1_customers_list**
> PaginatedCustomerList v1_customers_list(page=page)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.paginated_customer_list import PaginatedCustomerList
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
    api_instance = fraud_sdk_generated.CustomersApi(api_client)
    page = 56 # int | A page number within the paginated result set. (optional)

    try:
        api_response = api_instance.v1_customers_list(page=page)
        print("The response of CustomersApi->v1_customers_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->v1_customers_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 

### Return type

[**PaginatedCustomerList**](PaginatedCustomerList.md)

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

# **v1_customers_partial_update**
> Customer v1_customers_partial_update(id, patched_customer=patched_customer)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.customer import Customer
from fraud_sdk_generated.models.patched_customer import PatchedCustomer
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
    api_instance = fraud_sdk_generated.CustomersApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this customer.
    patched_customer = fraud_sdk_generated.PatchedCustomer() # PatchedCustomer |  (optional)

    try:
        api_response = api_instance.v1_customers_partial_update(id, patched_customer=patched_customer)
        print("The response of CustomersApi->v1_customers_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->v1_customers_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this customer. | 
 **patched_customer** | [**PatchedCustomer**](PatchedCustomer.md)|  | [optional] 

### Return type

[**Customer**](Customer.md)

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

# **v1_customers_retrieve**
> Customer v1_customers_retrieve(id)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.customer import Customer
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
    api_instance = fraud_sdk_generated.CustomersApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this customer.

    try:
        api_response = api_instance.v1_customers_retrieve(id)
        print("The response of CustomersApi->v1_customers_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomersApi->v1_customers_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this customer. | 

### Return type

[**Customer**](Customer.md)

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

