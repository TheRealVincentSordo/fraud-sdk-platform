
# PatchedRiskRule


## Properties

Name | Type
------------ | -------------
`id` | string
`name` | string
`description` | string
`isActive` | boolean
`ruleType` | [RuleTypeEnum](RuleTypeEnum.md)
`config` | any
`createdAt` | Date
`updatedAt` | Date

## Example

```typescript
import type { PatchedRiskRule } from '@fraud/sdk-generated'

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "name": null,
  "description": null,
  "isActive": null,
  "ruleType": null,
  "config": null,
  "createdAt": null,
  "updatedAt": null,
} satisfies PatchedRiskRule

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PatchedRiskRule
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


