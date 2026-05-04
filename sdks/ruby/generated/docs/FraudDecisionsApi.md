# FraudGenerated::FraudDecisionsApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**v1_fraud_decisions_evaluate_create**](FraudDecisionsApi.md#v1_fraud_decisions_evaluate_create) | **POST** /api/v1/fraud-decisions/evaluate |  |
| [**v1_fraud_decisions_list**](FraudDecisionsApi.md#v1_fraud_decisions_list) | **GET** /api/v1/fraud-decisions |  |
| [**v1_fraud_decisions_retrieve**](FraudDecisionsApi.md#v1_fraud_decisions_retrieve) | **GET** /api/v1/fraud-decisions/{id} |  |


## v1_fraud_decisions_evaluate_create

> <FraudDecision> v1_fraud_decisions_evaluate_create(fraud_evaluation)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::FraudDecisionsApi.new
fraud_evaluation = FraudGenerated::FraudEvaluation.new({transaction_id: 'transaction_id_example'}) # FraudEvaluation | 

begin
  
  result = api_instance.v1_fraud_decisions_evaluate_create(fraud_evaluation)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling FraudDecisionsApi->v1_fraud_decisions_evaluate_create: #{e}"
end
```

#### Using the v1_fraud_decisions_evaluate_create_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<FraudDecision>, Integer, Hash)> v1_fraud_decisions_evaluate_create_with_http_info(fraud_evaluation)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_fraud_decisions_evaluate_create_with_http_info(fraud_evaluation)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <FraudDecision>
rescue FraudGenerated::ApiError => e
  puts "Error when calling FraudDecisionsApi->v1_fraud_decisions_evaluate_create_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **fraud_evaluation** | [**FraudEvaluation**](FraudEvaluation.md) |  |  |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_fraud_decisions_list

> <PaginatedFraudDecisionList> v1_fraud_decisions_list(opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::FraudDecisionsApi.new
opts = {
  page: 56 # Integer | A page number within the paginated result set.
}

begin
  
  result = api_instance.v1_fraud_decisions_list(opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling FraudDecisionsApi->v1_fraud_decisions_list: #{e}"
end
```

#### Using the v1_fraud_decisions_list_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<PaginatedFraudDecisionList>, Integer, Hash)> v1_fraud_decisions_list_with_http_info(opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_fraud_decisions_list_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <PaginatedFraudDecisionList>
rescue FraudGenerated::ApiError => e
  puts "Error when calling FraudDecisionsApi->v1_fraud_decisions_list_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | A page number within the paginated result set. | [optional] |

### Return type

[**PaginatedFraudDecisionList**](PaginatedFraudDecisionList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## v1_fraud_decisions_retrieve

> <FraudDecision> v1_fraud_decisions_retrieve(id)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::FraudDecisionsApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this fraud decision.

begin
  
  result = api_instance.v1_fraud_decisions_retrieve(id)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling FraudDecisionsApi->v1_fraud_decisions_retrieve: #{e}"
end
```

#### Using the v1_fraud_decisions_retrieve_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<FraudDecision>, Integer, Hash)> v1_fraud_decisions_retrieve_with_http_info(id)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_fraud_decisions_retrieve_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <FraudDecision>
rescue FraudGenerated::ApiError => e
  puts "Error when calling FraudDecisionsApi->v1_fraud_decisions_retrieve_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this fraud decision. |  |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

