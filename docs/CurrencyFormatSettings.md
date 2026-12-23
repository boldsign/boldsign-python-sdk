# CurrencyFormatSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**currency_code** | **str** |  | [optional] 
**currency_display** | **str** |  | [optional] 
**group_separator** | **str** |  | [optional] 
**decimal_places** | **int** |  | [optional] 
**decimal_separator** | **str** |  | [optional] 
**digit_grouping** | **str** |  | [optional] 

## Example

```python
from boldsign.models.currency_format_settings import CurrencyFormatSettings

# TODO update the JSON string below
json = "{}"
# create an instance of CurrencyFormatSettings from a JSON string
currency_format_settings_instance = CurrencyFormatSettings.from_json(json)
# print the JSON string representation of the object
print(CurrencyFormatSettings.to_json())

# convert the object into a dict
currency_format_settings_dict = currency_format_settings_instance.to_dict()
# create an instance of CurrencyFormatSettings from a dict
currency_format_settings_from_dict = CurrencyFormatSettings.from_dict(currency_format_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


