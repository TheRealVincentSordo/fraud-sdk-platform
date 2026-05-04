
# PatchedTransaction


## Properties

Name | Type
------------ | -------------
`id` | string
`externalId` | string
`customer` | string
`user` | string
`amountCents` | number
`currency` | string
`merchant` | string
`ipAddress` | string
`status` | [StatusEnum](StatusEnum.md)
`createdAt` | Date
`updatedAt` | Date

## Example

```typescript
import type { PatchedTransaction } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "externalId": null,
  "customer": null,
  "user": null,
  "amountCents": null,
  "currency": null,
  "merchant": null,
  "ipAddress": null,
  "status": null,
  "createdAt": null,
  "updatedAt": null,
} satisfies PatchedTransaction

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PatchedTransaction
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


