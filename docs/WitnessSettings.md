# WitnessSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authentication_type** | **str** |  | [optional] 
**private_message** | **str** |  | [optional] 
**identity_verification_settings** | [**IdentityVerificationSettings**](IdentityVerificationSettings.md) |  | [optional] 
**kba_settings** | [**KbaSettings**](KbaSettings.md) |  | [optional] 

## Example

```python
from boldsign.models.witness_settings import WitnessSettings

# TODO update the JSON string below
json = "{}"
# create an instance of WitnessSettings from a JSON string
witness_settings_instance = WitnessSettings.from_json(json)
# print the JSON string representation of the object
print(WitnessSettings.to_json())

# convert the object into a dict
witness_settings_dict = witness_settings_instance.to_dict()
# create an instance of WitnessSettings from a dict
witness_settings_from_dict = WitnessSettings.from_dict(witness_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


