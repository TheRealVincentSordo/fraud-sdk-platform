# PatchedRiskRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**name** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**is_active** | **bool** |  | [optional] 
**rule_type** | [**RuleTypeEnum**](RuleTypeEnum.md) |  | [optional] 
**config** | **object** |  | [optional] 
**created_at** | **datetime** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 

## Example

```python
from fraud_sdk_generated.models.patched_risk_rule import PatchedRiskRule

# TODO update the JSON string below
json = "{}"
# create an instance of PatchedRiskRule from a JSON string
patched_risk_rule_instance = PatchedRiskRule.from_json(json)
# print the JSON string representation of the object
print(PatchedRiskRule.to_json())

# convert the object into a dict
patched_risk_rule_dict = patched_risk_rule_instance.to_dict()
# create an instance of PatchedRiskRule from a dict
patched_risk_rule_from_dict = PatchedRiskRule.from_dict(patched_risk_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


