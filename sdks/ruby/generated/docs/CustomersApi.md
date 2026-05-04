# FraudGenerated::CustomersApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**v1_customers_create**](CustomersApi.md#v1_customers_create) | **POST** /api/v1/customers |  |
| [**v1_customers_list**](CustomersApi.md#v1_customers_list) | **GET** /api/v1/customers |  |
| [**v1_customers_partial_update**](CustomersApi.md#v1_customers_partial_update) | **PATCH** /api/v1/customers/{id} |  |
| [**v1_customers_retrieve**](CustomersApi.md#v1_customers_retrieve) | **GET** /api/v1/customers/{id} |  |


## v1_customers_create

> <Customer> v1_customers_create(customer)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomersApi.new
customer = FraudGenerated::Customer.new({id: 'id_example', external_id: 'external_id_example', created_at: Time.now, updated_at: Time.now}) # Customer | 

begin
  
  result = api_instance.v1_customers_create(customer)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_create: #{e}"
end
```

#### Using the v1_customers_create_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Customer>, Integer, Hash)> v1_customers_create_with_http_info(customer)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customers_create_with_http_info(customer)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Customer>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_create_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **customer** | [**Customer**](Customer.md) |  |  |

### Return type

[**Customer**](Customer.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_customers_list

> <PaginatedCustomerList> v1_customers_list(opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomersApi.new
opts = {
  page: 56 # Integer | A page number within the paginated result set.
}

begin
  
  result = api_instance.v1_customers_list(opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_list: #{e}"
end
```

#### Using the v1_customers_list_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<PaginatedCustomerList>, Integer, Hash)> v1_customers_list_with_http_info(opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customers_list_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <PaginatedCustomerList>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_list_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | A page number within the paginated result set. | [optional] |

### Return type

[**PaginatedCustomerList**](PaginatedCustomerList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## v1_customers_partial_update

> <Customer> v1_customers_partial_update(id, opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomersApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this customer.
opts = {
  patched_customer: FraudGenerated::PatchedCustomer.new # PatchedCustomer | 
}

begin
  
  result = api_instance.v1_customers_partial_update(id, opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_partial_update: #{e}"
end
```

#### Using the v1_customers_partial_update_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Customer>, Integer, Hash)> v1_customers_partial_update_with_http_info(id, opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customers_partial_update_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Customer>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_partial_update_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this customer. |  |
| **patched_customer** | [**PatchedCustomer**](PatchedCustomer.md) |  | [optional] |

### Return type

[**Customer**](Customer.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_customers_retrieve

> <Customer> v1_customers_retrieve(id)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomersApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this customer.

begin
  
  result = api_instance.v1_customers_retrieve(id)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_retrieve: #{e}"
end
```

#### Using the v1_customers_retrieve_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Customer>, Integer, Hash)> v1_customers_retrieve_with_http_info(id)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customers_retrieve_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Customer>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomersApi->v1_customers_retrieve_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this customer. |  |

### Return type

[**Customer**](Customer.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

