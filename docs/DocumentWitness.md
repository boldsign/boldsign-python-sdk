# DocumentWitness


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumber**](PhoneNumber.md) |  | [optional] 
**form_fields** | [**List[FormField]**](FormField.md) |  | [optional] 

## Example

```python
from boldsign.models.document_witness import DocumentWitness

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentWitness from a JSON string
document_witness_instance = DocumentWitness.from_json(json)
# print the JSON string representation of the object
print(DocumentWitness.to_json())

# convert the object into a dict
document_witness_dict = document_witness_instance.to_dict()
# create an instance of DocumentWitness from a dict
document_witness_from_dict = DocumentWitness.from_dict(document_witness_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


