
# Customer


## Properties

Name | Type
------------ | -------------
`id` | string
`externalId` | string
`email` | string
`fullName` | string
`createdAt` | Date
`updatedAt` | Date

## Example

```typescript
import type { Customer } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "externalId": null,
  "email": null,
  "fullName": null,
  "createdAt": null,
  "updatedAt": null,
} satisfies Customer

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as Customer
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


