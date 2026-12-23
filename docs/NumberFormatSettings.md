# NumberFormatSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**group_separator** | **str** |  | [optional] 
**decimal_places** | **int** |  | [optional] 
**decimal_separator** | **str** |  | [optional] 
**digit_grouping** | **str** |  | [optional] 

## Example

```python
from boldsign.models.number_format_settings import NumberFormatSettings

# TODO update the JSON string below
json = "{}"
# create an instance of NumberFormatSettings from a JSON string
number_format_settings_instance = NumberFormatSettings.from_json(json)
# print the JSON string representation of the object
print(NumberFormatSettings.to_json())

# convert the object into a dict
number_format_settings_dict = number_format_settings_instance.to_dict()
# create an instance of NumberFormatSettings from a dict
number_format_settings_from_dict = NumberFormatSettings.from_dict(number_format_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


