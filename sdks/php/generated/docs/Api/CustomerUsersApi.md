# FraudGenerated\CustomerUsersApi



All URIs are relative to http://localhost:8000, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**v1CustomerUsersCreate()**](CustomerUsersApi.md#v1CustomerUsersCreate) | **POST** /api/v1/customer-users |  |
| [**v1CustomerUsersList()**](CustomerUsersApi.md#v1CustomerUsersList) | **GET** /api/v1/customer-users |  |
| [**v1CustomerUsersPartialUpdate()**](CustomerUsersApi.md#v1CustomerUsersPartialUpdate) | **PATCH** /api/v1/customer-users/{id} |  |
| [**v1CustomerUsersRetrieve()**](CustomerUsersApi.md#v1CustomerUsersRetrieve) | **GET** /api/v1/customer-users/{id} |  |


## `v1CustomerUsersCreate()`

```php
v1CustomerUsersCreate($customer_user): \FraudGenerated\Model\CustomerUser
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomerUsersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$customer_user = new \FraudGenerated\Model\CustomerUser(); // \FraudGenerated\Model\CustomerUser

try {
    $result = $apiInstance->v1CustomerUsersCreate($customer_user);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomerUsersApi->v1CustomerUsersCreate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **customer_user** | [**\FraudGenerated\Model\CustomerUser**](../Model/CustomerUser.md)|  | |

### Return type

[**\FraudGenerated\Model\CustomerUser**](../Model/CustomerUser.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1CustomerUsersList()`

```php
v1CustomerUsersList($page): \FraudGenerated\Model\PaginatedCustomerUserList
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomerUsersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | A page number within the paginated result set.

try {
    $result = $apiInstance->v1CustomerUsersList($page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomerUsersApi->v1CustomerUsersList: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| A page number within the paginated result set. | [optional] |

### Return type

[**\FraudGenerated\Model\PaginatedCustomerUserList**](../Model/PaginatedCustomerUserList.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1CustomerUsersPartialUpdate()`

```php
v1CustomerUsersPartialUpdate($id, $patched_customer_user): \FraudGenerated\Model\CustomerUser
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomerUsersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this customer user.
$patched_customer_user = new \FraudGenerated\Model\PatchedCustomerUser(); // \FraudGenerated\Model\PatchedCustomerUser

try {
    $result = $apiInstance->v1CustomerUsersPartialUpdate($id, $patched_customer_user);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomerUsersApi->v1CustomerUsersPartialUpdate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this customer user. | |
| **patched_customer_user** | [**\FraudGenerated\Model\PatchedCustomerUser**](../Model/PatchedCustomerUser.md)|  | [optional] |

### Return type

[**\FraudGenerated\Model\CustomerUser**](../Model/CustomerUser.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1CustomerUsersRetrieve()`

```php
v1CustomerUsersRetrieve($id): \FraudGenerated\Model\CustomerUser
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\CustomerUsersApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this customer user.

try {
    $result = $apiInstance->v1CustomerUsersRetrieve($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling CustomerUsersApi->v1CustomerUsersRetrieve: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this customer user. | |

### Return type

[**\FraudGenerated\Model\CustomerUser**](../Model/CustomerUser.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
