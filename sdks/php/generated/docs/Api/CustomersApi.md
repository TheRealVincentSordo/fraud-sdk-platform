# FraudGenerated\CustomersApi



All URIs are relative to http://localhost:8000, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**v1CustomersCreate()**](CustomersApi.md#v1CustomersCreate) | **POST** /api/v1/customers |  |
| [**v1CustomersList()**](CustomersApi.md#v1CustomersList) | **GET** /api/v1/customers |  |
| [**v1CustomersPartialUpdate()**](CustomersApi.md#v1CustomersPartialUpdate) | **PATCH** /api/v1/customers/{id} |  |
| [**v1CustomersRetrieve()**](CustomersApi.md#v1CustomersRetrieve) | **GET** /api/v1/customers/{id} |  |


## `v1CustomersCreate()`

```php
v1CustomersCreate($customer): \FraudGenerated\Model\Customer
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$customer = new \FraudGenerated\Model\Customer(); // \FraudGenerated\Model\Customer

try {
    $result = $apiInstance->v1CustomersCreate($customer);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomersApi->v1CustomersCreate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **customer** | [**\FraudGenerated\Model\Customer**](../Model/Customer.md)|  | |

### Return type

[**\FraudGenerated\Model\Customer**](../Model/Customer.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1CustomersList()`

```php
v1CustomersList($page): \FraudGenerated\Model\PaginatedCustomerList
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | A page number within the paginated result set.

try {
    $result = $apiInstance->v1CustomersList($page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomersApi->v1CustomersList: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| A page number within the paginated result set. | [optional] |

### Return type

[**\FraudGenerated\Model\PaginatedCustomerList**](../Model/PaginatedCustomerList.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1CustomersPartialUpdate()`

```php
v1CustomersPartialUpdate($id, $patched_customer): \FraudGenerated\Model\Customer
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this customer.
$patched_customer = new \FraudGenerated\Model\PatchedCustomer(); // \FraudGenerated\Model\PatchedCustomer

try {
    $result = $apiInstance->v1CustomersPartialUpdate($id, $patched_customer);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomersApi->v1CustomersPartialUpdate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this customer. | |
| **patched_customer** | [**\FraudGenerated\Model\PatchedCustomer**](../Model/PatchedCustomer.md)|  | [optional] |

### Return type

[**\FraudGenerated\Model\Customer**](../Model/Customer.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1CustomersRetrieve()`

```php
v1CustomersRetrieve($id): \FraudGenerated\Model\Customer
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this customer.

try {
    $result = $apiInstance->v1CustomersRetrieve($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomersApi->v1CustomersRetrieve: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this customer. | |

### Return type

[**\FraudGenerated\Model\Customer**](../Model/Customer.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
