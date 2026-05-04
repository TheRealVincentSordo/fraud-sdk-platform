# FraudGenerated::Transaction

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  | [readonly] |
| **external_id** | **String** |  |  |
| **customer** | **String** |  |  |
| **user** | **String** |  | [optional] |
| **amount_cents** | **Integer** |  |  |
| **currency** | **String** |  | [optional] |
| **merchant** | **String** |  |  |
| **ip_address** | **String** |  | [optional] |
| **status** | [**StatusEnum**](StatusEnum.md) |  | [optional] |
| **created_at** | **Time** |  | [readonly] |
| **updated_at** | **Time** |  | [readonly] |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::Transaction.new(
  id: null,
  external_id: null,
  customer: null,
  user: null,
  amount_cents: null,
  currency: null,
  merchant: null,
  ip_address: null,
  status: null,
  created_at: null,
  updated_at: null
)
```

