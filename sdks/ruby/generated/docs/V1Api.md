# FraudGenerated::V1Api

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**v1_fraud_decisions_create**](V1Api.md#v1_fraud_decisions_create) | **POST** /api/v1/fraud-decisions |  |
| [**v1_fraud_decisions_partial_update**](V1Api.md#v1_fraud_decisions_partial_update) | **PATCH** /api/v1/fraud-decisions/{id} |  |


## v1_fraud_decisions_create

> <FraudDecision> v1_fraud_decisions_create(fraud_decision)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::V1Api.new
fraud_decision = FraudGenerated::FraudDecision.new({id: 'id_example', transaction: 'transaction_example', score: 37, decision: FraudGenerated::DecisionEnum::APPROVE, reasons: 3.56, created_at: Time.now}) # FraudDecision | 

begin
  
  result = api_instance.v1_fraud_decisions_create(fraud_decision)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling V1Api->v1_fraud_decisions_create: #{e}"
end
```

#### Using the v1_fraud_decisions_create_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<FraudDecision>, Integer, Hash)> v1_fraud_decisions_create_with_http_info(fraud_decision)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_fraud_decisions_create_with_http_info(fraud_decision)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <FraudDecision>
rescue FraudGenerated::ApiError => e
  puts "Error when calling V1Api->v1_fraud_decisions_create_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **fraud_decision** | [**FraudDecision**](FraudDecision.md) |  |  |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_fraud_decisions_partial_update

> <FraudDecision> v1_fraud_decisions_partial_update(id, opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::V1Api.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this fraud decision.
opts = {
  patched_fraud_decision: FraudGenerated::PatchedFraudDecision.new # PatchedFraudDecision | 
}

begin
  
  result = api_instance.v1_fraud_decisions_partial_update(id, opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling V1Api->v1_fraud_decisions_partial_update: #{e}"
end
```

#### Using the v1_fraud_decisions_partial_update_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<FraudDecision>, Integer, Hash)> v1_fraud_decisions_partial_update_with_http_info(id, opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_fraud_decisions_partial_update_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <FraudDecision>
rescue FraudGenerated::ApiError => e
  puts "Error when calling V1Api->v1_fraud_decisions_partial_update_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this fraud decision. |  |
| **patched_fraud_decision** | [**PatchedFraudDecision**](PatchedFraudDecision.md) |  | [optional] |

### Return type

[**FraudDecision**](FraudDecision.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json

