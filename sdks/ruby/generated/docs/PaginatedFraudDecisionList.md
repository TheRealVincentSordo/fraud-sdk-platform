# FraudGenerated::PaginatedFraudDecisionList

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **count** | **Integer** |  |  |
| **_next** | **String** |  | [optional] |
| **previous** | **String** |  | [optional] |
| **results** | [**Array&lt;FraudDecision&gt;**](FraudDecision.md) |  |  |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::PaginatedFraudDecisionList.new(
  count: 123,
  _next: http://api.example.org/accounts/?page&#x3D;4,
  previous: http://api.example.org/accounts/?page&#x3D;2,
  results: null
)
```

