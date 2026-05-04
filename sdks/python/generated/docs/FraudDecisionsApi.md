# fraud_sdk_generated.FraudDecisionsApi

All URIs are relative to *http://localhost:8000*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_fraud_decisions_evaluate_create**](FraudDecisionsApi.md#v1_fraud_decisions_evaluate_create) | **POST** /api/v1/fraud-decisions/evaluate | 
[**v1_fraud_decisions_list**](FraudDecisionsApi.md#v1_fraud_decisions_list) | **GET** /api/v1/fraud-decisions | 
[**v1_fraud_decisions_retrieve**](FraudDecisionsApi.md#v1_fraud_decisions_retrieve) | **GET** /api/v1/fraud-decisions/{id} | 


# **v1_fraud_decisions_evaluate_create**
> FraudDecision v1_fraud_decisions_evaluate_create(fraud_evaluation)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.fraud_decision import FraudDecision
from fraud_sdk_generated.models.fraud_evaluation import FraudEvaluation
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
    api_instance = fraud_sdk_generated.FraudDecisionsApi(api_client)
    fraud_evaluation = fraud_sdk_generated.FraudEvaluation() # FraudEvaluation | 

    try:
        api_response = api_instance.v1_fraud_decisions_evaluate_create(fraud_evaluation)
        print("The response of FraudDecisionsApi->v1_fraud_decisions_evaluate_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FraudDecisionsApi->v1_fraud_decisions_evaluate_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **fraud_evaluation** | [**FraudEvaluation**](FraudEvaluation.md)|  | 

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
**201** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_fraud_decisions_list**
> PaginatedFraudDecisionList v1_fraud_decisions_list(page=page)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.paginated_fraud_decision_list import PaginatedFraudDecisionList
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
    api_instance = fraud_sdk_generated.FraudDecisionsApi(api_client)
    page = 56 # int | A page number within the paginated result set. (optional)

    try:
        api_response = api_instance.v1_fraud_decisions_list(page=page)
        print("The response of FraudDecisionsApi->v1_fraud_decisions_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FraudDecisionsApi->v1_fraud_decisions_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 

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
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_fraud_decisions_retrieve**
> FraudDecision v1_fraud_decisions_retrieve(id)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.fraud_decision import FraudDecision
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
    api_instance = fraud_sdk_generated.FraudDecisionsApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this fraud decision.

    try:
        api_response = api_instance.v1_fraud_decisions_retrieve(id)
        print("The response of FraudDecisionsApi->v1_fraud_decisions_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling FraudDecisionsApi->v1_fraud_decisions_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this fraud decision. | 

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
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

