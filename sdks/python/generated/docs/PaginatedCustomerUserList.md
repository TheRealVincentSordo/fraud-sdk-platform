# PaginatedCustomerUserList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[CustomerUser]**](CustomerUser.md) |  | 

## Example

```python
from fraud_sdk_generated.models.paginated_customer_user_list import PaginatedCustomerUserList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedCustomerUserList from a JSON string
paginated_customer_user_list_instance = PaginatedCustomerUserList.from_json(json)
# print the JSON string representation of the object
print(PaginatedCustomerUserList.to_json())

# convert the object into a dict
paginated_customer_user_list_dict = paginated_customer_user_list_instance.to_dict()
# create an instance of PaginatedCustomerUserList from a dict
paginated_customer_user_list_from_dict = PaginatedCustomerUserList.from_dict(paginated_customer_user_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


