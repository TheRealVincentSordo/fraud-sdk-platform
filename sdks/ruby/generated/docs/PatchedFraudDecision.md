# FraudGenerated::PatchedFraudDecision

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  | [optional][readonly] |
| **transaction** | **String** |  | [optional] |
| **score** | **Integer** |  | [optional][readonly] |
| **decision** | [**DecisionEnum**](DecisionEnum.md) |  | [optional][readonly] |
| **reasons** | **Object** |  | [optional][readonly] |
| **created_at** | **Time** |  | [optional][readonly] |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::PatchedFraudDecision.new(
  id: null,
  transaction: null,
  score: null,
  decision: null,
  reasons: null,
  created_at: null
)
```

