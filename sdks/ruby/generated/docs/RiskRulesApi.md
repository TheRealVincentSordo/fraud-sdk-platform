# FraudGenerated::RiskRulesApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**v1_risk_rules_create**](RiskRulesApi.md#v1_risk_rules_create) | **POST** /api/v1/risk-rules |  |
| [**v1_risk_rules_list**](RiskRulesApi.md#v1_risk_rules_list) | **GET** /api/v1/risk-rules |  |
| [**v1_risk_rules_partial_update**](RiskRulesApi.md#v1_risk_rules_partial_update) | **PATCH** /api/v1/risk-rules/{id} |  |
| [**v1_risk_rules_retrieve**](RiskRulesApi.md#v1_risk_rules_retrieve) | **GET** /api/v1/risk-rules/{id} |  |


## v1_risk_rules_create

> <RiskRule> v1_risk_rules_create(risk_rule)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::RiskRulesApi.new
risk_rule = FraudGenerated::RiskRule.new({id: 'id_example', name: 'name_example', rule_type: FraudGenerated::RuleTypeEnum::AMOUNT_THRESHOLD, created_at: Time.now, updated_at: Time.now}) # RiskRule | 

begin
  
  result = api_instance.v1_risk_rules_create(risk_rule)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_create: #{e}"
end
```

#### Using the v1_risk_rules_create_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<RiskRule>, Integer, Hash)> v1_risk_rules_create_with_http_info(risk_rule)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_risk_rules_create_with_http_info(risk_rule)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <RiskRule>
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_create_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **risk_rule** | [**RiskRule**](RiskRule.md) |  |  |

### Return type

[**RiskRule**](RiskRule.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_risk_rules_list

> <PaginatedRiskRuleList> v1_risk_rules_list(opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::RiskRulesApi.new
opts = {
  page: 56 # Integer | A page number within the paginated result set.
}

begin
  
  result = api_instance.v1_risk_rules_list(opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_list: #{e}"
end
```

#### Using the v1_risk_rules_list_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<PaginatedRiskRuleList>, Integer, Hash)> v1_risk_rules_list_with_http_info(opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_risk_rules_list_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <PaginatedRiskRuleList>
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_list_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | A page number within the paginated result set. | [optional] |

### Return type

[**PaginatedRiskRuleList**](PaginatedRiskRuleList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## v1_risk_rules_partial_update

> <RiskRule> v1_risk_rules_partial_update(id, opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::RiskRulesApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this risk rule.
opts = {
  patched_risk_rule: FraudGenerated::PatchedRiskRule.new # PatchedRiskRule | 
}

begin
  
  result = api_instance.v1_risk_rules_partial_update(id, opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_partial_update: #{e}"
end
```

#### Using the v1_risk_rules_partial_update_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<RiskRule>, Integer, Hash)> v1_risk_rules_partial_update_with_http_info(id, opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_risk_rules_partial_update_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <RiskRule>
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_partial_update_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this risk rule. |  |
| **patched_risk_rule** | [**PatchedRiskRule**](PatchedRiskRule.md) |  | [optional] |

### Return type

[**RiskRule**](RiskRule.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_risk_rules_retrieve

> <RiskRule> v1_risk_rules_retrieve(id)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::RiskRulesApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this risk rule.

begin
  
  result = api_instance.v1_risk_rules_retrieve(id)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_retrieve: #{e}"
end
```

#### Using the v1_risk_rules_retrieve_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<RiskRule>, Integer, Hash)> v1_risk_rules_retrieve_with_http_info(id)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_risk_rules_retrieve_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <RiskRule>
rescue FraudGenerated::ApiError => e
  puts "Error when calling RiskRulesApi->v1_risk_rules_retrieve_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this risk rule. |  |

### Return type

[**RiskRule**](RiskRule.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

