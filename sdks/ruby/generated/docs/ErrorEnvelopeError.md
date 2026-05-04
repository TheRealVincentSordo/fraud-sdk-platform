# FraudGenerated::ErrorEnvelopeError

## Properties

| Name | Type | Description | Notes |
| ---- | ---- | ----------- | ----- |
| **code** | **String** |  |  |
| **message** | **String** |  |  |
| **details** | **Hash&lt;String, Object&gt;** |  |  |

## Example

```ruby
require 'fraud-sdk-generated'

instance = FraudGenerated::ErrorEnvelopeError.new(
  code: validation_error,
  message: Request validation failed,
  details: null
)
```

