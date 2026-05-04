# PaginatedCustomerList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[Customer]**](Customer.md) |  | 

## Example

```python
from fraud_sdk_generated.models.paginated_customer_list import PaginatedCustomerList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedCustomerList from a JSON string
paginated_customer_list_instance = PaginatedCustomerList.from_json(json)
# print the JSON string representation of the object
print(PaginatedCustomerList.to_json())

# convert the object into a dict
paginated_customer_list_dict = paginated_customer_list_instance.to_dict()
# create an instance of PaginatedCustomerList from a dict
paginated_customer_list_from_dict = PaginatedCustomerList.from_dict(paginated_customer_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


