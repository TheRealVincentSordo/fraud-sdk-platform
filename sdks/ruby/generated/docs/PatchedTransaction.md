# FraudGenerated::PatchedTransaction

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  | [optional][readonly] |
| **external_id** | **String** |  | [optional] |
| **customer** | **String** |  | [optional] |
| **user** | **String** |  | [optional] |
| **amount_cents** | **Integer** |  | [optional] |
| **currency** | **String** |  | [optional] |
| **merchant** | **String** |  | [optional] |
| **ip_address** | **String** |  | [optional] |
| **status** | [**StatusEnum**](StatusEnum.md) |  | [optional] |
| **created_at** | **Time** |  | [optional][readonly] |
| **updated_at** | **Time** |  | [optional][readonly] |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::PatchedTransaction.new(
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

