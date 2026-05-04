# PatchedFraudDecision


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**transaction** | **UUID** |  | [optional] 
**score** | **int** |  | [optional] [readonly] 
**decision** | [**DecisionEnum**](DecisionEnum.md) |  | [optional] [readonly] 
**reasons** | **object** |  | [optional] [readonly] 
**created_at** | **datetime** |  | [optional] [readonly] 

## Example

```python
from fraud_sdk_generated.models.patched_fraud_decision import PatchedFraudDecision

# TODO update the JSON string below
json = "{}"
# create an instance of PatchedFraudDecision from a JSON string
patched_fraud_decision_instance = PatchedFraudDecision.from_json(json)
# print the JSON string representation of the object
print(PatchedFraudDecision.to_json())

# convert the object into a dict
patched_fraud_decision_dict = patched_fraud_decision_instance.to_dict()
# create an instance of PatchedFraudDecision from a dict
patched_fraud_decision_from_dict = PatchedFraudDecision.from_dict(patched_fraud_decision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


