# PaginatedTransactionList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[Transaction]**](Transaction.md) |  | 

## Example

```python
from fraud_sdk_generated.models.paginated_transaction_list import PaginatedTransactionList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedTransactionList from a JSON string
paginated_transaction_list_instance = PaginatedTransactionList.from_json(json)
# print the JSON string representation of the object
print(PaginatedTransactionList.to_json())

# convert the object into a dict
paginated_transaction_list_dict = paginated_transaction_list_instance.to_dict()
# create an instance of PaginatedTransactionList from a dict
paginated_transaction_list_from_dict = PaginatedTransactionList.from_dict(paginated_transaction_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


