# DocumentWitnessDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**is_authentication_failed** | **bool** |  | [optional] [default to False]
**is_delivery_failed** | **bool** |  | [optional] [default to False]
**is_viewed** | **bool** |  | [optional] [default to False]
**occupation** | **str** |  | [optional] 
**address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumber**](PhoneNumber.md) |  | [optional] 
**form_fields** | [**List[DocumentFormFields]**](DocumentFormFields.md) |  | [optional] 

## Example

```python
from boldsign.models.document_witness_details import DocumentWitnessDetails

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentWitnessDetails from a JSON string
document_witness_details_instance = DocumentWitnessDetails.from_json(json)
# print the JSON string representation of the object
print(DocumentWitnessDetails.to_json())

# convert the object into a dict
document_witness_details_dict = document_witness_details_instance.to_dict()
# create an instance of DocumentWitnessDetails from a dict
document_witness_details_from_dict = DocumentWitnessDetails.from_dict(document_witness_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


