# FraudGenerated::RiskRule

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  | [readonly] |
| **name** | **String** |  |  |
| **description** | **String** |  | [optional] |
| **is_active** | **Boolean** |  | [optional] |
| **rule_type** | [**RuleTypeEnum**](RuleTypeEnum.md) |  |  |
| **config** | **Object** |  | [optional] |
| **created_at** | **Time** |  | [readonly] |
| **updated_at** | **Time** |  | [readonly] |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::RiskRule.new(
  id: null,
  name: null,
  description: null,
  is_active: null,
  rule_type: null,
  config: null,
  created_at: null,
  updated_at: null
)
```

