# PatchedTransaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**external_id** | **str** |  | [optional] 
**customer** | **UUID** |  | [optional] 
**user** | **UUID** |  | [optional] 
**amount_cents** | **int** |  | [optional] 
**currency** | **str** |  | [optional] 
**merchant** | **str** |  | [optional] 
**ip_address** | **str** |  | [optional] 
**status** | [**StatusEnum**](StatusEnum.md) |  | [optional] 
**created_at** | **datetime** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 

## Example

```python
from fraud_sdk_generated.models.patched_transaction import PatchedTransaction

# TODO update the JSON string below
json = "{}"
# create an instance of PatchedTransaction from a JSON string
patched_transaction_instance = PatchedTransaction.from_json(json)
# print the JSON string representation of the object
print(PatchedTransaction.to_json())

# convert the object into a dict
patched_transaction_dict = patched_transaction_instance.to_dict()
# create an instance of PatchedTransaction from a dict
patched_transaction_from_dict = PatchedTransaction.from_dict(patched_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


