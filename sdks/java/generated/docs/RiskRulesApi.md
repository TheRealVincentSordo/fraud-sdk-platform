# RiskRulesApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1RiskRulesCreate**](RiskRulesApi.md#v1RiskRulesCreate) | **POST** /api/v1/risk-rules |  |
| [**v1RiskRulesList**](RiskRulesApi.md#v1RiskRulesList) | **GET** /api/v1/risk-rules |  |
| [**v1RiskRulesPartialUpdate**](RiskRulesApi.md#v1RiskRulesPartialUpdate) | **PATCH** /api/v1/risk-rules/{id} |  |
| [**v1RiskRulesRetrieve**](RiskRulesApi.md#v1RiskRulesRetrieve) | **GET** /api/v1/risk-rules/{id} |  |


<a id="v1RiskRulesCreate"></a>
# **v1RiskRulesCreate**
> RiskRule v1RiskRulesCreate(riskRule)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.RiskRulesApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    RiskRulesApi apiInstance = new RiskRulesApi(defaultClient);
    RiskRule riskRule = new RiskRule(); // RiskRule | 
    try {
      RiskRule result = apiInstance.v1RiskRulesCreate(riskRule);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RiskRulesApi#v1RiskRulesCreate");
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
| **riskRule** | [**RiskRule**](RiskRule.md)|  | |

### Return type

[**RiskRule**](RiskRule.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **201** |  |  -  |

<a id="v1RiskRulesList"></a>
# **v1RiskRulesList**
> PaginatedRiskRuleList v1RiskRulesList(page)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.RiskRulesApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    RiskRulesApi apiInstance = new RiskRulesApi(defaultClient);
    Integer page = 56; // Integer | A page number within the paginated result set.
    try {
      PaginatedRiskRuleList result = apiInstance.v1RiskRulesList(page);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RiskRulesApi#v1RiskRulesList");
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

[**PaginatedRiskRuleList**](PaginatedRiskRuleList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

<a id="v1RiskRulesPartialUpdate"></a>
# **v1RiskRulesPartialUpdate**
> RiskRule v1RiskRulesPartialUpdate(id, patchedRiskRule)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.RiskRulesApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    RiskRulesApi apiInstance = new RiskRulesApi(defaultClient);
    UUID id = UUID.randomUUID(); // UUID | A UUID string identifying this risk rule.
    PatchedRiskRule patchedRiskRule = new PatchedRiskRule(); // PatchedRiskRule | 
    try {
      RiskRule result = apiInstance.v1RiskRulesPartialUpdate(id, patchedRiskRule);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RiskRulesApi#v1RiskRulesPartialUpdate");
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
| **id** | **UUID**| A UUID string identifying this risk rule. | |
| **patchedRiskRule** | [**PatchedRiskRule**](PatchedRiskRule.md)|  | [optional] |

### Return type

[**RiskRule**](RiskRule.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

<a id="v1RiskRulesRetrieve"></a>
# **v1RiskRulesRetrieve**
> RiskRule v1RiskRulesRetrieve(id)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.RiskRulesApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    RiskRulesApi apiInstance = new RiskRulesApi(defaultClient);
    UUID id = UUID.randomUUID(); // UUID | A UUID string identifying this risk rule.
    try {
      RiskRule result = apiInstance.v1RiskRulesRetrieve(id);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling RiskRulesApi#v1RiskRulesRetrieve");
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
| **id** | **UUID**| A UUID string identifying this risk rule. | |

### Return type

[**RiskRule**](RiskRule.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

