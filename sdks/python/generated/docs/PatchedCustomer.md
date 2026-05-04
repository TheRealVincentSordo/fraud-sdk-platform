# PatchedCustomer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**external_id** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**full_name** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 

## Example

```python
from fraud_sdk_generated.models.patched_customer import PatchedCustomer

# TODO update the JSON string below
json = "{}"
# create an instance of PatchedCustomer from a JSON string
patched_customer_instance = PatchedCustomer.from_json(json)
# print the JSON string representation of the object
print(PatchedCustomer.to_json())

# convert the object into a dict
patched_customer_dict = patched_customer_instance.to_dict()
# create an instance of PatchedCustomer from a dict
patched_customer_from_dict = PatchedCustomer.from_dict(patched_customer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


