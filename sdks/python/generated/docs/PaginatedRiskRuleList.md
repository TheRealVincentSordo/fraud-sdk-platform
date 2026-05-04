# PaginatedRiskRuleList


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **int** |  | 
**next** | **str** |  | [optional] 
**previous** | **str** |  | [optional] 
**results** | [**List[RiskRule]**](RiskRule.md) |  | 

## Example

```python
from fraud_sdk_generated.models.paginated_risk_rule_list import PaginatedRiskRuleList

# TODO update the JSON string below
json = "{}"
# create an instance of PaginatedRiskRuleList from a JSON string
paginated_risk_rule_list_instance = PaginatedRiskRuleList.from_json(json)
# print the JSON string representation of the object
print(PaginatedRiskRuleList.to_json())

# convert the object into a dict
paginated_risk_rule_list_dict = paginated_risk_rule_list_instance.to_dict()
# create an instance of PaginatedRiskRuleList from a dict
paginated_risk_rule_list_from_dict = PaginatedRiskRuleList.from_dict(paginated_risk_rule_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


