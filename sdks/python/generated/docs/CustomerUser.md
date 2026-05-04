# CustomerUser


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **UUID** |  | [readonly] 
**customer** | **UUID** |  | 
**external_id** | **str** |  | 
**email** | **str** |  | 
**full_name** | **str** |  | 
**role** | **str** |  | [optional] 
**created_at** | **datetime** |  | [readonly] 
**updated_at** | **datetime** |  | [readonly] 

## Example

```python
from fraud_sdk_generated.models.customer_user import CustomerUser

# TODO update the JSON string below
json = "{}"
# create an instance of CustomerUser from a JSON string
customer_user_instance = CustomerUser.from_json(json)
# print the JSON string representation of the object
print(CustomerUser.to_json())

# convert the object into a dict
customer_user_dict = customer_user_instance.to_dict()
# create an instance of CustomerUser from a dict
customer_user_from_dict = CustomerUser.from_dict(customer_user_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


