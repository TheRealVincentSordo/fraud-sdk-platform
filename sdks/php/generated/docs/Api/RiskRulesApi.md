# FraudGenerated\RiskRulesApi



All URIs are relative to http://localhost:8000, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**v1RiskRulesCreate()**](RiskRulesApi.md#v1RiskRulesCreate) | **POST** /api/v1/risk-rules |  |
| [**v1RiskRulesList()**](RiskRulesApi.md#v1RiskRulesList) | **GET** /api/v1/risk-rules |  |
| [**v1RiskRulesPartialUpdate()**](RiskRulesApi.md#v1RiskRulesPartialUpdate) | **PATCH** /api/v1/risk-rules/{id} |  |
| [**v1RiskRulesRetrieve()**](RiskRulesApi.md#v1RiskRulesRetrieve) | **GET** /api/v1/risk-rules/{id} |  |


## `v1RiskRulesCreate()`

```php
v1RiskRulesCreate($risk_rule): \FraudGenerated\Model\RiskRule
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\RiskRulesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$risk_rule = new \FraudGenerated\Model\RiskRule(); // \FraudGenerated\Model\RiskRule

try {
    $result = $apiInstance->v1RiskRulesCreate($risk_rule);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling RiskRulesApi->v1RiskRulesCreate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **risk_rule** | [**\FraudGenerated\Model\RiskRule**](../Model/RiskRule.md)|  | |

### Return type

[**\FraudGenerated\Model\RiskRule**](../Model/RiskRule.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1RiskRulesList()`

```php
v1RiskRulesList($page): \FraudGenerated\Model\PaginatedRiskRuleList
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\RiskRulesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$page = 56; // int | A page number within the paginated result set.

try {
    $result = $apiInstance->v1RiskRulesList($page);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling RiskRulesApi->v1RiskRulesList: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **page** | **int**| A page number within the paginated result set. | [optional] |

### Return type

[**\FraudGenerated\Model\PaginatedRiskRuleList**](../Model/PaginatedRiskRuleList.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1RiskRulesPartialUpdate()`

```php
v1RiskRulesPartialUpdate($id, $patched_risk_rule): \FraudGenerated\Model\RiskRule
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\RiskRulesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this risk rule.
$patched_risk_rule = new \FraudGenerated\Model\PatchedRiskRule(); // \FraudGenerated\Model\PatchedRiskRule

try {
    $result = $apiInstance->v1RiskRulesPartialUpdate($id, $patched_risk_rule);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling RiskRulesApi->v1RiskRulesPartialUpdate: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this risk rule. | |
| **patched_risk_rule** | [**\FraudGenerated\Model\PatchedRiskRule**](../Model/PatchedRiskRule.md)|  | [optional] |

### Return type

[**\FraudGenerated\Model\RiskRule**](../Model/RiskRule.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `v1RiskRulesRetrieve()`

```php
v1RiskRulesRetrieve($id): \FraudGenerated\Model\RiskRule
```



### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer (API key) authorization: bearerAuth
$config = FraudGenerated\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new FraudGenerated\Api\RiskRulesApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$id = 'id_example'; // string | A UUID string identifying this risk rule.

try {
    $result = $apiInstance->v1RiskRulesRetrieve($id);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling RiskRulesApi->v1RiskRulesRetrieve: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **id** | **string**| A UUID string identifying this risk rule. | |

### Return type

[**\FraudGenerated\Model\RiskRule**](../Model/RiskRule.md)

### Authorization

[bearerAuth](../../README.md#bearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
