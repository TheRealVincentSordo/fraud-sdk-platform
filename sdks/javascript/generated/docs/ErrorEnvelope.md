
# ErrorEnvelope


## Properties

Name | Type
------------ | -------------
`error` | [ErrorEnvelopeError](ErrorEnvelopeError.md)
`requestId` | string

## Example

```typescript
import type { ErrorEnvelope } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "error": null,
  "requestId": null,
} satisfies ErrorEnvelope

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ErrorEnvelope
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


