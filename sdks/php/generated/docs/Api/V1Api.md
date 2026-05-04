# FraudGenerated\V1Api



All URIs are relative to http://localhost:8000, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**v1FraudDecisionsCreate()**](V1Api.md#v1FraudDecisionsCreate) | **POST** /api/v1/fraud-decisions |  |
| [**v1FraudDecisionsPartialUpdate()**](V1Api.md#v1FraudDecisionsPartialUpdate) | **PATCH** /api/v1/fraud-decisions/{id} |  |


## `v1FraudDecisionsCreate()`

```php
v1FraudDecisionsCreate($fraud_decision): \FraudGenerated\Model\FraudDecision
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\V1Api(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$fraud_decision = new \FraudGenerated\Model\FraudDecision(); // \FraudGenerated\Model\FraudDecision

try {
    $result = $apiInstance->v1FraudDecisionsCreate($fraud_decision);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling V1Api->v1FraudDecisionsCreate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **fraud_decision** | [**\FraudGenerated\Model\FraudDecision**](../Model/FraudDecision.md)|  | |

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

## `v1FraudDecisionsPartialUpdate()`

```php
v1FraudDecisionsPartialUpdate($id, $patched_fraud_decision): \FraudGenerated\Model\FraudDecision
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\V1Api(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this fraud decision.
$patched_fraud_decision = new \FraudGenerated\Model\PatchedFraudDecision(); // \FraudGenerated\Model\PatchedFraudDecision

try {
    $result = $apiInstance->v1FraudDecisionsPartialUpdate($id, $patched_fraud_decision);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling V1Api->v1FraudDecisionsPartialUpdate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this fraud decision. | |
| **patched_fraud_decision** | [**\FraudGenerated\Model\PatchedFraudDecision**](../Model/PatchedFraudDecision.md)|  | [optional] |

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
