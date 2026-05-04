# PaginatedFraudDecisionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[FraudDecision]**](FraudDecision.md) |  | 

## Example

```python
from fraud_sdk_generated.models.paginated_fraud_decision_list import PaginatedFraudDecisionList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedFraudDecisionList from a JSON string
paginated_fraud_decision_list_instance = PaginatedFraudDecisionList.from_json(json)
# print the JSON string representation of the object
print(PaginatedFraudDecisionList.to_json())

# convert the object into a dict
paginated_fraud_decision_list_dict = paginated_fraud_decision_list_instance.to_dict()
# create an instance of PaginatedFraudDecisionList from a dict
paginated_fraud_decision_list_from_dict = PaginatedFraudDecisionList.from_dict(paginated_fraud_decision_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


