# FraudGenerated\FraudDecisionsApi



All URIs are relative to http://localhost:8000, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**v1FraudDecisionsEvaluateCreate()**](FraudDecisionsApi.md#v1FraudDecisionsEvaluateCreate) | **POST** /api/v1/fraud-decisions/evaluate |  |
| [**v1FraudDecisionsList()**](FraudDecisionsApi.md#v1FraudDecisionsList) | **GET** /api/v1/fraud-decisions |  |
| [**v1FraudDecisionsRetrieve()**](FraudDecisionsApi.md#v1FraudDecisionsRetrieve) | **GET** /api/v1/fraud-decisions/{id} |  |


## `v1FraudDecisionsEvaluateCreate()`

```php
v1FraudDecisionsEvaluateCreate($fraud_evaluation): \FraudGenerated\Model\FraudDecision
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\FraudDecisionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$fraud_evaluation = new \FraudGenerated\Model\FraudEvaluation(); // \FraudGenerated\Model\FraudEvaluation

try {
    $result = $apiInstance->v1FraudDecisionsEvaluateCreate($fraud_evaluation);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling FraudDecisionsApi->v1FraudDecisionsEvaluateCreate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **fraud_evaluation** | [**\FraudGenerated\Model\FraudEvaluation**](../Model/FraudEvaluation.md)|  | |

### Return type

[**\FraudGenerated\Model\FraudDecision**](../Model/FraudDecision.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1FraudDecisionsList()`

```php
v1FraudDecisionsList($page): \FraudGenerated\Model\PaginatedFraudDecisionList
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\FraudDecisionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | A page number within the paginated result set.

try {
    $result = $apiInstance->v1FraudDecisionsList($page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling FraudDecisionsApi->v1FraudDecisionsList: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| A page number within the paginated result set. | [optional] |

### Return type

[**\FraudGenerated\Model\PaginatedFraudDecisionList**](../Model/PaginatedFraudDecisionList.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1FraudDecisionsRetrieve()`

```php
v1FraudDecisionsRetrieve($id): \FraudGenerated\Model\FraudDecision
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\FraudDecisionsApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this fraud decision.

try {
    $result = $apiInstance->v1FraudDecisionsRetrieve($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling FraudDecisionsApi->v1FraudDecisionsRetrieve: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this fraud decision. | |

### Return type

[**\FraudGenerated\Model\FraudDecision**](../Model/FraudDecision.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
