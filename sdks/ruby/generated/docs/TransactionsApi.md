# FraudGenerated::TransactionsApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**v1_transactions_create**](TransactionsApi.md#v1_transactions_create) | **POST** /api/v1/transactions |  |
| [**v1_transactions_list**](TransactionsApi.md#v1_transactions_list) | **GET** /api/v1/transactions |  |
| [**v1_transactions_partial_update**](TransactionsApi.md#v1_transactions_partial_update) | **PATCH** /api/v1/transactions/{id} |  |
| [**v1_transactions_retrieve**](TransactionsApi.md#v1_transactions_retrieve) | **GET** /api/v1/transactions/{id} |  |


## v1_transactions_create

> <Transaction> v1_transactions_create(transaction)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::TransactionsApi.new
transaction = FraudGenerated::Transaction.new({id: 'id_example', external_id: 'external_id_example', customer: 'customer_example', amount_cents: 3.56, merchant: 'merchant_example', created_at: Time.now, updated_at: Time.now}) # Transaction | 

begin
  
  result = api_instance.v1_transactions_create(transaction)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_create: #{e}"
end
```

#### Using the v1_transactions_create_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Transaction>, Integer, Hash)> v1_transactions_create_with_http_info(transaction)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_transactions_create_with_http_info(transaction)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Transaction>
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_create_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **transaction** | [**Transaction**](Transaction.md) |  |  |

### Return type

[**Transaction**](Transaction.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_transactions_list

> <PaginatedTransactionList> v1_transactions_list(opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::TransactionsApi.new
opts = {
  page: 56 # Integer | A page number within the paginated result set.
}

begin
  
  result = api_instance.v1_transactions_list(opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_list: #{e}"
end
```

#### Using the v1_transactions_list_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<PaginatedTransactionList>, Integer, Hash)> v1_transactions_list_with_http_info(opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_transactions_list_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <PaginatedTransactionList>
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_list_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | A page number within the paginated result set. | [optional] |

### Return type

[**PaginatedTransactionList**](PaginatedTransactionList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## v1_transactions_partial_update

> <Transaction> v1_transactions_partial_update(id, opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::TransactionsApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this transaction.
opts = {
  patched_transaction: FraudGenerated::PatchedTransaction.new # PatchedTransaction | 
}

begin
  
  result = api_instance.v1_transactions_partial_update(id, opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_partial_update: #{e}"
end
```

#### Using the v1_transactions_partial_update_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Transaction>, Integer, Hash)> v1_transactions_partial_update_with_http_info(id, opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_transactions_partial_update_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Transaction>
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_partial_update_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this transaction. |  |
| **patched_transaction** | [**PatchedTransaction**](PatchedTransaction.md) |  | [optional] |

### Return type

[**Transaction**](Transaction.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_transactions_retrieve

> <Transaction> v1_transactions_retrieve(id)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::TransactionsApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this transaction.

begin
  
  result = api_instance.v1_transactions_retrieve(id)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_retrieve: #{e}"
end
```

#### Using the v1_transactions_retrieve_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<Transaction>, Integer, Hash)> v1_transactions_retrieve_with_http_info(id)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_transactions_retrieve_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <Transaction>
rescue FraudGenerated::ApiError => e
  puts "Error when calling TransactionsApi->v1_transactions_retrieve_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this transaction. |  |

### Return type

[**Transaction**](Transaction.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

