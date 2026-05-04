# V1Api

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1FraudDecisionsCreate**](V1Api.md#v1FraudDecisionsCreate) | **POST** /api/v1/fraud-decisions |  |
| [**v1FraudDecisionsPartialUpdate**](V1Api.md#v1FraudDecisionsPartialUpdate) | **PATCH** /api/v1/fraud-decisions/{id} |  |


<a id="v1FraudDecisionsCreate"></a>
# **v1FraudDecisionsCreate**
> FraudDecision v1FraudDecisionsCreate(fraudDecision)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.V1Api;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    V1Api apiInstance = new V1Api(defaultClient);
    FraudDecision fraudDecision = new FraudDecision(); // FraudDecision | 
    try {
      FraudDecision result = apiInstance.v1FraudDecisionsCreate(fraudDecision);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling V1Api#v1FraudDecisionsCreate");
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
| **fraudDecision** | [**FraudDecision**](FraudDecision.md)|  | |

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

<a id="v1FraudDecisionsPartialUpdate"></a>
# **v1FraudDecisionsPartialUpdate**
> FraudDecision v1FraudDecisionsPartialUpdate(id, patchedFraudDecision)



### Example
```java
// Import classes:
import org.openapitools.client.ApiClient;
import org.openapitools.client.ApiException;
import org.openapitools.client.Configuration;
import org.openapitools.client.auth.*;
import org.openapitools.client.models.*;
import org.openapitools.client.api.V1Api;

public class Example {
  public static void main(String[] args) {
    ApiClient defaultClient = Configuration.getDefaultApiClient();
    defaultClient.setBasePath("http://localhost:8000");
    
    // Configure HTTP bearer authorization: bearerAuth
    HttpBearerAuth bearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("bearerAuth");
    bearerAuth.setBearerToken("BEARER TOKEN");

    V1Api apiInstance = new V1Api(defaultClient);
    UUID id = UUID.randomUUID(); // UUID | A UUID string identifying this fraud decision.
    PatchedFraudDecision patchedFraudDecision = new PatchedFraudDecision(); // PatchedFraudDecision | 
    try {
      FraudDecision result = apiInstance.v1FraudDecisionsPartialUpdate(id, patchedFraudDecision);
      System.out.println(result);
    } catch (ApiException e) {
      System.err.println("Exception when calling V1Api#v1FraudDecisionsPartialUpdate");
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
| **patchedFraudDecision** | [**PatchedFraudDecision**](PatchedFraudDecision.md)|  | [optional] |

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
| **200** |  |  -  |

