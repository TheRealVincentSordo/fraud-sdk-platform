# FraudGenerated\TransactionsApi



All URIs are relative to http://localhost:8000, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**v1TransactionsCreate()**](TransactionsApi.md#v1TransactionsCreate) | **POST** /api/v1/transactions |  |
| [**v1TransactionsList()**](TransactionsApi.md#v1TransactionsList) | **GET** /api/v1/transactions |  |
| [**v1TransactionsPartialUpdate()**](TransactionsApi.md#v1TransactionsPartialUpdate) | **PATCH** /api/v1/transactions/{id} |  |
| [**v1TransactionsRetrieve()**](TransactionsApi.md#v1TransactionsRetrieve) | **GET** /api/v1/transactions/{id} |  |


## `v1TransactionsCreate()`

```php
v1TransactionsCreate($transaction): \FraudGenerated\Model\Transaction
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\TransactionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$transaction = new \FraudGenerated\Model\Transaction(); // \FraudGenerated\Model\Transaction

try {
    $result = $apiInstance->v1TransactionsCreate($transaction);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TransactionsApi->v1TransactionsCreate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **transaction** | [**\FraudGenerated\Model\Transaction**](../Model/Transaction.md)|  | |

### Return type

[**\FraudGenerated\Model\Transaction**](../Model/Transaction.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1TransactionsList()`

```php
v1TransactionsList($page): \FraudGenerated\Model\PaginatedTransactionList
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\TransactionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | A page number within the paginated result set.

try {
    $result = $apiInstance->v1TransactionsList($page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TransactionsApi->v1TransactionsList: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| A page number within the paginated result set. | [optional] |

### Return type

[**\FraudGenerated\Model\PaginatedTransactionList**](../Model/PaginatedTransactionList.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1TransactionsPartialUpdate()`

```php
v1TransactionsPartialUpdate($id, $patched_transaction): \FraudGenerated\Model\Transaction
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\TransactionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this transaction.
$patched_transaction = new \FraudGenerated\Model\PatchedTransaction(); // \FraudGenerated\Model\PatchedTransaction

try {
    $result = $apiInstance->v1TransactionsPartialUpdate($id, $patched_transaction);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TransactionsApi->v1TransactionsPartialUpdate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this transaction. | |
| **patched_transaction** | [**\FraudGenerated\Model\PatchedTransaction**](../Model/PatchedTransaction.md)|  | [optional] |

### Return type

[**\FraudGenerated\Model\Transaction**](../Model/Transaction.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1TransactionsRetrieve()`

```php
v1TransactionsRetrieve($id): \FraudGenerated\Model\Transaction
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\TransactionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this transaction.

try {
    $result = $apiInstance->v1TransactionsRetrieve($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling TransactionsApi->v1TransactionsRetrieve: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this transaction. | |

### Return type

[**\FraudGenerated\Model\Transaction**](../Model/Transaction.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
