# FraudDecisionsApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1FraudDecisionsEvaluateCreate**](FraudDecisionsApi.md#v1FraudDecisionsEvaluateCreate) | **POST** /api/v1/fraud-decisions/evaluate |  |
| [**v1FraudDecisionsList**](FraudDecisionsApi.md#v1FraudDecisionsList) | **GET** /api/v1/fraud-decisions |  |
| [**v1FraudDecisionsRetrieve**](FraudDecisionsApi.md#v1FraudDecisionsRetrieve) | **GET** /api/v1/fraud-decisions/{id} |  |


<a id="v1FraudDecisionsEvaluateCreate"></a>
# **v1FraudDecisionsEvaluateCreate**
> FraudDecision v1FraudDecisionsEvaluateCreate(fraudEvaluation)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.FraudDecisionsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    FraudDecisionsApi apiInstance = new FraudDecisionsApi(defaultClient);
    FraudEvaluation fraudEvaluation = new FraudEvaluation(); // FraudEvaluation | 
    try {
      FraudDecision result = apiInstance.v1FraudDecisionsEvaluateCreate(fraudEvaluation);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling FraudDecisionsApi#v1FraudDecisionsEvaluateCreate");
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
| **fraudEvaluation** | [**FraudEvaluation**](FraudEvaluation.md)|  | |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **201** |  |  -  |

<a id="v1FraudDecisionsList"></a>
# **v1FraudDecisionsList**
> PaginatedFraudDecisionList v1FraudDecisionsList(page)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.FraudDecisionsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    FraudDecisionsApi apiInstance = new FraudDecisionsApi(defaultClient);
    Integer page = 56; // Integer | A page number within the paginated result set.
    try {
      PaginatedFraudDecisionList result = apiInstance.v1FraudDecisionsList(page);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling FraudDecisionsApi#v1FraudDecisionsList");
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

[**PaginatedFraudDecisionList**](PaginatedFraudDecisionList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

<a id="v1FraudDecisionsRetrieve"></a>
# **v1FraudDecisionsRetrieve**
> FraudDecision v1FraudDecisionsRetrieve(id)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.FraudDecisionsApi;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    FraudDecisionsApi apiInstance = new FraudDecisionsApi(defaultClient);
    UUID id = UUID.randomUUID(); // UUID | A UUID string identifying this fraud decision.
    try {
      FraudDecision result = apiInstance.v1FraudDecisionsRetrieve(id);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling FraudDecisionsApi#v1FraudDecisionsRetrieve");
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
| **id** | **UUID**| A UUID string identifying this fraud decision. | |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

