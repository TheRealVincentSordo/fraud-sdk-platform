
# PatchedFraudDecision


## Properties

Name | Type
------------ | -------------
`id` | string
`transaction` | string
`score` | number
`decision` | [DecisionEnum](DecisionEnum.md)
`reasons` | any
`createdAt` | Date

## Example

```typescript
import type { PatchedFraudDecision } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "transaction": null,
  "score": null,
  "decision": null,
  "reasons": null,
  "createdAt": null,
} satisfies PatchedFraudDecision

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PatchedFraudDecision
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


