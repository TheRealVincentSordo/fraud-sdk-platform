# fraud_sdk_generated.RiskRulesApi

All URIs are relative to *http://localhost:8000*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_risk_rules_create**](RiskRulesApi.md#v1_risk_rules_create) | **POST** /api/v1/risk-rules | 
[**v1_risk_rules_list**](RiskRulesApi.md#v1_risk_rules_list) | **GET** /api/v1/risk-rules | 
[**v1_risk_rules_partial_update**](RiskRulesApi.md#v1_risk_rules_partial_update) | **PATCH** /api/v1/risk-rules/{id} | 
[**v1_risk_rules_retrieve**](RiskRulesApi.md#v1_risk_rules_retrieve) | **GET** /api/v1/risk-rules/{id} | 


# **v1_risk_rules_create**
> RiskRule v1_risk_rules_create(risk_rule)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.risk_rule import RiskRule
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
    api_instance = fraud_sdk_generated.RiskRulesApi(api_client)
    risk_rule = fraud_sdk_generated.RiskRule() # RiskRule | 

    try:
        api_response = api_instance.v1_risk_rules_create(risk_rule)
        print("The response of RiskRulesApi->v1_risk_rules_create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RiskRulesApi->v1_risk_rules_create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **risk_rule** | [**RiskRule**](RiskRule.md)|  | 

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
**201** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_risk_rules_list**
> PaginatedRiskRuleList v1_risk_rules_list(page=page)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.paginated_risk_rule_list import PaginatedRiskRuleList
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
    api_instance = fraud_sdk_generated.RiskRulesApi(api_client)
    page = 56 # int | A page number within the paginated result set. (optional)

    try:
        api_response = api_instance.v1_risk_rules_list(page=page)
        print("The response of RiskRulesApi->v1_risk_rules_list:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RiskRulesApi->v1_risk_rules_list: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **page** | **int**| A page number within the paginated result set. | [optional] 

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
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_risk_rules_partial_update**
> RiskRule v1_risk_rules_partial_update(id, patched_risk_rule=patched_risk_rule)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.patched_risk_rule import PatchedRiskRule
from fraud_sdk_generated.models.risk_rule import RiskRule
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
    api_instance = fraud_sdk_generated.RiskRulesApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this risk rule.
    patched_risk_rule = fraud_sdk_generated.PatchedRiskRule() # PatchedRiskRule |  (optional)

    try:
        api_response = api_instance.v1_risk_rules_partial_update(id, patched_risk_rule=patched_risk_rule)
        print("The response of RiskRulesApi->v1_risk_rules_partial_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RiskRulesApi->v1_risk_rules_partial_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this risk rule. | 
 **patched_risk_rule** | [**PatchedRiskRule**](PatchedRiskRule.md)|  | [optional] 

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
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **v1_risk_rules_retrieve**
> RiskRule v1_risk_rules_retrieve(id)

### Example

* Bearer (API key) Authentication (bearerAuth):

```python
import fraud_sdk_generated
from fraud_sdk_generated.models.risk_rule import RiskRule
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
    api_instance = fraud_sdk_generated.RiskRulesApi(api_client)
    id = UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d') # UUID | A UUID string identifying this risk rule.

    try:
        api_response = api_instance.v1_risk_rules_retrieve(id)
        print("The response of RiskRulesApi->v1_risk_rules_retrieve:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RiskRulesApi->v1_risk_rules_retrieve: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **UUID**| A UUID string identifying this risk rule. | 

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
**200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

