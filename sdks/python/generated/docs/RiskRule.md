# RiskRule


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [readonly] 
**name** | **str** |  | 
**description** | **str** |  | [optional] 
**is_active** | **bool** |  | [optional] 
**rule_type** | [**RuleTypeEnum**](RuleTypeEnum.md) |  | 
**config** | **object** |  | [optional] 
**created_at** | **datetime** |  | [readonly] 
**updated_at** | **datetime** |  | [readonly] 

## Example

```python
from fraud_sdk_generated.models.risk_rule import RiskRule

# TODO update the JSON string below
json = "{}"
# create an instance of RiskRule from a JSON string
risk_rule_instance = RiskRule.from_json(json)
# print the JSON string representation of the object
print(RiskRule.to_json())

# convert the object into a dict
risk_rule_dict = risk_rule_instance.to_dict()
# create an instance of RiskRule from a dict
risk_rule_from_dict = RiskRule.from_dict(risk_rule_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


