# fraud_sdk_generated.CustomerUsersApi

All URIs are relative to *http://localhost:8000*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_customer_users_create**](CustomerUsersApi.md#v1_customer_users_create) | **POST** /api/v1/customer-users | 
[**v1_customer_users_list**](CustomerUsersApi.md#v1_customer_users_list) | **GET** /api/v1/customer-users | 
[**v1_customer_users_partial_update**](CustomerUsersApi.md#v1_customer_users_partial_update) | **PATCH** /api/v1/customer-users/{id} | 
[**v1_customer_users_retrieve**](CustomerUsersApi.md#v1_customer_users_retrieve) | **GET** /api/v1/customer-users/{id} | 


# **v1_customer_users_create**
> CustomerUser v1_customer_users_create(customer_user)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.customer_user import CustomerUser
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
    api_instance = fraud_sdk_generated.CustomerUsersApi(api_client)
    customer_user = fraud_sdk_generated.CustomerUser() # CustomerUser | 

    try:
        api_response = api_instance.v1_customer_users_create(customer_user)
        print("The response of CustomerUsersApi->v1_customer_users_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomerUsersApi->v1_customer_users_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **customer_user** | [**CustomerUser**](CustomerUser.md)|  | 

### Return type

[**CustomerUser**](CustomerUser.md)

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

# **v1_customer_users_list**
> PaginatedCustomerUserList v1_customer_users_list(page=page)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.paginated_customer_user_list import PaginatedCustomerUserList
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
    api_instance = fraud_sdk_generated.CustomerUsersApi(api_client)
    page = 56 # int | A page number within the paginated result set. (optional)

    try:
        api_response = api_instance.v1_customer_users_list(page=page)
        print("The response of CustomerUsersApi->v1_customer_users_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomerUsersApi->v1_customer_users_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 

### Return type

[**PaginatedCustomerUserList**](PaginatedCustomerUserList.md)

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

# **v1_customer_users_partial_update**
> CustomerUser v1_customer_users_partial_update(id, patched_customer_user=patched_customer_user)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.customer_user import CustomerUser
from fraud_sdk_generated.models.patched_customer_user import PatchedCustomerUser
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
    api_instance = fraud_sdk_generated.CustomerUsersApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this customer user.
    patched_customer_user = fraud_sdk_generated.PatchedCustomerUser() # PatchedCustomerUser |  (optional)

    try:
        api_response = api_instance.v1_customer_users_partial_update(id, patched_customer_user=patched_customer_user)
        print("The response of CustomerUsersApi->v1_customer_users_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomerUsersApi->v1_customer_users_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this customer user. | 
 **patched_customer_user** | [**PatchedCustomerUser**](PatchedCustomerUser.md)|  | [optional] 

### Return type

[**CustomerUser**](CustomerUser.md)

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

# **v1_customer_users_retrieve**
> CustomerUser v1_customer_users_retrieve(id)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.customer_user import CustomerUser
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
    api_instance = fraud_sdk_generated.CustomerUsersApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this customer user.

    try:
        api_response = api_instance.v1_customer_users_retrieve(id)
        print("The response of CustomerUsersApi->v1_customer_users_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CustomerUsersApi->v1_customer_users_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this customer user. | 

### Return type

[**CustomerUser**](CustomerUser.md)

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

