# CustomFormatSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block_lengths** | **List[int]** |  | [optional] 
**allow_numbers** | **bool** |  | [optional] 
**allow_uppercase** | **bool** |  | [optional] 
**allow_lowercase** | **bool** |  | [optional] 
**prefix** | **str** |  | [optional] 
**block_separator** | **str** |  | [optional] 

## Example

```python
from boldsign.models.custom_format_settings import CustomFormatSettings

# TODO update the JSON string below
json = "{}"
# create an instance of CustomFormatSettings from a JSON string
custom_format_settings_instance = CustomFormatSettings.from_json(json)
# print the JSON string representation of the object
print(CustomFormatSettings.to_json())

# convert the object into a dict
custom_format_settings_dict = custom_format_settings_instance.to_dict()
# create an instance of CustomFormatSettings from a dict
custom_format_settings_from_dict = CustomFormatSettings.from_dict(custom_format_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


