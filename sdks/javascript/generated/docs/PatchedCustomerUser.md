
# PatchedCustomerUser


## Properties

Name | Type
------------ | -------------
`id` | string
`customer` | string
`externalId` | string
`email` | string
`fullName` | string
`role` | string
`createdAt` | Date
`updatedAt` | Date

## Example

```typescript
import type { PatchedCustomerUser } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "customer": null,
  "externalId": null,
  "email": null,
  "fullName": null,
  "role": null,
  "createdAt": null,
  "updatedAt": null,
} satisfies PatchedCustomerUser

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PatchedCustomerUser
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


