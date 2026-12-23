# EditDocumentWitness


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumber**](PhoneNumber.md) |  | [optional] 
**form_fields** | [**List[EditFormField]**](EditFormField.md) |  | [optional] 

## Example

```python
from boldsign.models.edit_document_witness import EditDocumentWitness

# TODO update the JSON string below
json = "{}"
# create an instance of EditDocumentWitness from a JSON string
edit_document_witness_instance = EditDocumentWitness.from_json(json)
# print the JSON string representation of the object
print(EditDocumentWitness.to_json())

# convert the object into a dict
edit_document_witness_dict = edit_document_witness_instance.to_dict()
# create an instance of EditDocumentWitness from a dict
edit_document_witness_from_dict = EditDocumentWitness.from_dict(edit_document_witness_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


