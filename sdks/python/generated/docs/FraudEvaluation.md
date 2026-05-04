# FraudEvaluation


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_id** | **UUID** |  | 

## Example

```python
from fraud_sdk_generated.models.fraud_evaluation import FraudEvaluation

# TODO update the JSON string below
json = "{}"
# create an instance of FraudEvaluation from a JSON string
fraud_evaluation_instance = FraudEvaluation.from_json(json)
# print the JSON string representation of the object
print(FraudEvaluation.to_json())

# convert the object into a dict
fraud_evaluation_dict = fraud_evaluation_instance.to_dict()
# create an instance of FraudEvaluation from a dict
fraud_evaluation_from_dict = FraudEvaluation.from_dict(fraud_evaluation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


