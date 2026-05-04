# FraudGenerated::PatchedRiskRule

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  | [optional][readonly] |
| **name** | **String** |  | [optional] |
| **description** | **String** |  | [optional] |
| **is_active** | **Boolean** |  | [optional] |
| **rule_type** | [**RuleTypeEnum**](RuleTypeEnum.md) |  | [optional] |
| **config** | **Object** |  | [optional] |
| **created_at** | **Time** |  | [optional][readonly] |
| **updated_at** | **Time** |  | [optional][readonly] |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::PatchedRiskRule.new(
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

