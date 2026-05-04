# PatchedCustomerUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [optional] [readonly] 
**customer** | **UUID** |  | [optional] 
**external_id** | **str** |  | [optional] 
**email** | **str** |  | [optional] 
**full_name** | **str** |  | [optional] 
**role** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] [readonly] 
**updated_at** | **datetime** |  | [optional] [readonly] 

## Example

```python
from fraud_sdk_generated.models.patched_customer_user import PatchedCustomerUser

# TODO update the JSON string below
json = "{}"
# create an instance of PatchedCustomerUser from a JSON string
patched_customer_user_instance = PatchedCustomerUser.from_json(json)
# print the JSON string representation of the object
print(PatchedCustomerUser.to_json())

# convert the object into a dict
patched_customer_user_dict = patched_customer_user_instance.to_dict()
# create an instance of PatchedCustomerUser from a dict
patched_customer_user_from_dict = PatchedCustomerUser.from_dict(patched_customer_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


