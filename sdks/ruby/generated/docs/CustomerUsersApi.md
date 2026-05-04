# FraudGenerated::CustomerUsersApi

All URIs are relative to *http://localhost:8000*

| Method | HTTP request | Description |
| ------ | ------------ | ----------- |
| [**v1_customer_users_create**](CustomerUsersApi.md#v1_customer_users_create) | **POST** /api/v1/customer-users |  |
| [**v1_customer_users_list**](CustomerUsersApi.md#v1_customer_users_list) | **GET** /api/v1/customer-users |  |
| [**v1_customer_users_partial_update**](CustomerUsersApi.md#v1_customer_users_partial_update) | **PATCH** /api/v1/customer-users/{id} |  |
| [**v1_customer_users_retrieve**](CustomerUsersApi.md#v1_customer_users_retrieve) | **GET** /api/v1/customer-users/{id} |  |


## v1_customer_users_create

> <CustomerUser> v1_customer_users_create(customer_user)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomerUsersApi.new
customer_user = FraudGenerated::CustomerUser.new({id: 'id_example', customer: 'customer_example', external_id: 'external_id_example', email: 'email_example', full_name: 'full_name_example', created_at: Time.now, updated_at: Time.now}) # CustomerUser | 

begin
  
  result = api_instance.v1_customer_users_create(customer_user)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_create: #{e}"
end
```

#### Using the v1_customer_users_create_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<CustomerUser>, Integer, Hash)> v1_customer_users_create_with_http_info(customer_user)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customer_users_create_with_http_info(customer_user)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <CustomerUser>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_create_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **customer_user** | [**CustomerUser**](CustomerUser.md) |  |  |

### Return type

[**CustomerUser**](CustomerUser.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_customer_users_list

> <PaginatedCustomerUserList> v1_customer_users_list(opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomerUsersApi.new
opts = {
  page: 56 # Integer | A page number within the paginated result set.
}

begin
  
  result = api_instance.v1_customer_users_list(opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_list: #{e}"
end
```

#### Using the v1_customer_users_list_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<PaginatedCustomerUserList>, Integer, Hash)> v1_customer_users_list_with_http_info(opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customer_users_list_with_http_info(opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <PaginatedCustomerUserList>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_list_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **page** | **Integer** | A page number within the paginated result set. | [optional] |

### Return type

[**PaginatedCustomerUserList**](PaginatedCustomerUserList.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json


## v1_customer_users_partial_update

> <CustomerUser> v1_customer_users_partial_update(id, opts)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomerUsersApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this customer user.
opts = {
  patched_customer_user: FraudGenerated::PatchedCustomerUser.new # PatchedCustomerUser | 
}

begin
  
  result = api_instance.v1_customer_users_partial_update(id, opts)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_partial_update: #{e}"
end
```

#### Using the v1_customer_users_partial_update_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<CustomerUser>, Integer, Hash)> v1_customer_users_partial_update_with_http_info(id, opts)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customer_users_partial_update_with_http_info(id, opts)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <CustomerUser>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_partial_update_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this customer user. |  |
| **patched_customer_user** | [**PatchedCustomerUser**](PatchedCustomerUser.md) |  | [optional] |

### Return type

[**CustomerUser**](CustomerUser.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: application/json, application/x-www-form-urlencoded, multipart/form-data
- **Accept**: application/json


## v1_customer_users_retrieve

> <CustomerUser> v1_customer_users_retrieve(id)



### Examples

```ruby
require 'time'
require 'fraud-sdk-generated'
# setup authorization
FraudGenerated.configure do |config|
  # Configure Bearer authorization (API key): bearerAuth
  config.access_token = 'YOUR_BEARER_TOKEN'
end

api_instance = FraudGenerated::CustomerUsersApi.new
id = '38400000-8cf0-11bd-b23e-10b96e4ef00d' # String | A UUID string identifying this customer user.

begin
  
  result = api_instance.v1_customer_users_retrieve(id)
  p result
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_retrieve: #{e}"
end
```

#### Using the v1_customer_users_retrieve_with_http_info variant

This returns an Array which contains the response data, status code and headers.

> <Array(<CustomerUser>, Integer, Hash)> v1_customer_users_retrieve_with_http_info(id)

```ruby
begin
  
  data, status_code, headers = api_instance.v1_customer_users_retrieve_with_http_info(id)
  p status_code # => 2xx
  p headers # => { ... }
  p data # => <CustomerUser>
rescue FraudGenerated::ApiError => e
  puts "Error when calling CustomerUsersApi->v1_customer_users_retrieve_with_http_info: #{e}"
end
```

### Parameters

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** | A UUID string identifying this customer user. |  |

### Return type

[**CustomerUser**](CustomerUser.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

