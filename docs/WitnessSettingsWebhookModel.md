# WitnessSettingsWebhookModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authentication_type** | **str** |  | [optional] 

## Example

```python
from boldsign.models.witness_settings_webhook_model import WitnessSettingsWebhookModel

# TODO update the JSON string below
json = "{}"
# create an instance of WitnessSettingsWebhookModel from a JSON string
witness_settings_webhook_model_instance = WitnessSettingsWebhookModel.from_json(json)
# print the JSON string representation of the object
print(WitnessSettingsWebhookModel.to_json())

# convert the object into a dict
witness_settings_webhook_model_dict = witness_settings_webhook_model_instance.to_dict()
# create an instance of WitnessSettingsWebhookModel from a dict
witness_settings_webhook_model_from_dict = WitnessSettingsWebhookModel.from_dict(witness_settings_webhook_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


