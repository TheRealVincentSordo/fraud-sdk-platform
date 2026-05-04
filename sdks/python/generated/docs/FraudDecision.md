# FraudDecision


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [readonly] 
**transaction** | **UUID** |  | 
**score** | **int** |  | [readonly] 
**decision** | [**DecisionEnum**](DecisionEnum.md) |  | [readonly] 
**reasons** | **object** |  | [readonly] 
**created_at** | **datetime** |  | [readonly] 

## Example

```python
from fraud_sdk_generated.models.fraud_decision import FraudDecision

# TODO update the JSON string below
json = "{}"
# create an instance of FraudDecision from a JSON string
fraud_decision_instance = FraudDecision.from_json(json)
# print the JSON string representation of the object
print(FraudDecision.to_json())

# convert the object into a dict
fraud_decision_dict = fraud_decision_instance.to_dict()
# create an instance of FraudDecision from a dict
fraud_decision_from_dict = FraudDecision.from_dict(fraud_decision_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


