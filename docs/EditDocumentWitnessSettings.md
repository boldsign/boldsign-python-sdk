# EditDocumentWitnessSettings


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**authentication_type** | **str** |  | [optional] 
**private_message** | **str** |  | [optional] 
**identity_verification_settings** | [**IdentityVerificationSettings**](IdentityVerificationSettings.md) |  | [optional] 
**kba_settings** | [**KbaSettings**](KbaSettings.md) |  | [optional] 

## Example

```python
from boldsign.models.edit_document_witness_settings import EditDocumentWitnessSettings

# TODO update the JSON string below
json = "{}"
# create an instance of EditDocumentWitnessSettings from a JSON string
edit_document_witness_settings_instance = EditDocumentWitnessSettings.from_json(json)
# print the JSON string representation of the object
print(EditDocumentWitnessSettings.to_json())

# convert the object into a dict
edit_document_witness_settings_dict = edit_document_witness_settings_instance.to_dict()
# create an instance of EditDocumentWitnessSettings from a dict
edit_document_witness_settings_from_dict = EditDocumentWitnessSettings.from_dict(edit_document_witness_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


