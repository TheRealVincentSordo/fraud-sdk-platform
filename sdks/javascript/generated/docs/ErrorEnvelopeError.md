
# ErrorEnvelopeError


## Properties

Name | Type
------------ | -------------
`code` | string
`message` | string
`details` | { [key: string]: any; }

## Example

```typescript
import type { ErrorEnvelopeError } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "code": validation_error,
  "message": Request validation failed,
  "details": null,
} satisfies ErrorEnvelopeError

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ErrorEnvelopeError
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


