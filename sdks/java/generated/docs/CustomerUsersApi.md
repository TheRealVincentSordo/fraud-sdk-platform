# CustomerUsersApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1CustomerUsersCreate**](CustomerUsersApi.md#v1CustomerUsersCreate) | **POST** /api/v1/customer-users |  |
| [**v1CustomerUsersList**](CustomerUsersApi.md#v1CustomerUsersList) | **GET** /api/v1/customer-users |  |
| [**v1CustomerUsersPartialUpdate**](CustomerUsersApi.md#v1CustomerUsersPartialUpdate) | **PATCH** /api/v1/customer-users/{id} |  |
| [**v1CustomerUsersRetrieve**](CustomerUsersApi.md#v1CustomerUsersRetrieve) | **GET** /api/v1/customer-users/{id} |  |


<a id="v1CustomerUsersCreate"></a>
# **v1CustomerUsersCreate**
> CustomerUser v1CustomerUsersCreate(customerUser)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.CustomerUsersApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    CustomerUsersApi apiInstance = new CustomerUsersApi(defaultClient);
    CustomerUser customerUser = new CustomerUser(); // CustomerUser | 
    try {
      CustomerUser result = apiInstance.v1CustomerUsersCreate(customerUser);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling CustomerUsersApi#v1CustomerUsersCreate");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **customerUser** | [**CustomerUser**](CustomerUser.md)|  | |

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
| **201** |  |  -  |

<a id="v1CustomerUsersList"></a>
# **v1CustomerUsersList**
> PaginatedCustomerUserList v1CustomerUsersList(page)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.CustomerUsersApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    CustomerUsersApi apiInstance = new CustomerUsersApi(defaultClient);
    Integer page = 56; // Integer | A page number within the paginated result set.
    try {
      PaginatedCustomerUserList result = apiInstance.v1CustomerUsersList(page);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling CustomerUsersApi#v1CustomerUsersList");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **page** | **Integer**| A page number within the paginated result set. | [optional] |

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
| **200** |  |  -  |

<a id="v1CustomerUsersPartialUpdate"></a>
# **v1CustomerUsersPartialUpdate**
> CustomerUser v1CustomerUsersPartialUpdate(id, patchedCustomerUser)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.CustomerUsersApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    CustomerUsersApi apiInstance = new CustomerUsersApi(defaultClient);
    UUID id = UUID.randomUUID(); // UUID | A UUID string identifying this customer user.
    PatchedCustomerUser patchedCustomerUser = new PatchedCustomerUser(); // PatchedCustomerUser | 
    try {
      CustomerUser result = apiInstance.v1CustomerUsersPartialUpdate(id, patchedCustomerUser);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling CustomerUsersApi#v1CustomerUsersPartialUpdate");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **id** | **UUID**| A UUID string identifying this customer user. | |
| **patchedCustomerUser** | [**PatchedCustomerUser**](PatchedCustomerUser.md)|  | [optional] |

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
| **200** |  |  -  |

<a id="v1CustomerUsersRetrieve"></a>
# **v1CustomerUsersRetrieve**
> CustomerUser v1CustomerUsersRetrieve(id)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.CustomerUsersApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    CustomerUsersApi apiInstance = new CustomerUsersApi(defaultClient);
    UUID id = UUID.randomUUID(); // UUID | A UUID string identifying this customer user.
    try {
      CustomerUser result = apiInstance.v1CustomerUsersRetrieve(id);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling CustomerUsersApi#v1CustomerUsersRetrieve");
      System.err.println("Status code: " + e.getCode());
      System.err.println("Reason: " + e.getResponseBody());
      System.err.println("Response headers: " + e.getResponseHeaders());
      e.printStackTrace();
    }
  }
}
```

### Parameters

| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **id** | **UUID**| A UUID string identifying this customer user. | |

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
| **200** |  |  -  |

