# FraudGenerated::FraudDecision

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **id** | **String** |  | [readonly] |
| **transaction** | **String** |  |  |
| **score** | **Integer** |  | [readonly] |
| **decision** | [**DecisionEnum**](DecisionEnum.md) |  | [readonly] |
| **reasons** | **Object** |  | [readonly] |
| **created_at** | **Time** |  | [readonly] |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::FraudDecision.new(
  id: null,
  transaction: null,
  score: null,
  decision: null,
  reasons: null,
  created_at: null
)
```

