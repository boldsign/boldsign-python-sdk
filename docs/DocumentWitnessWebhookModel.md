# DocumentWitnessWebhookModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**status** | **str** |  | [optional] 
**occupation** | **str** |  | [optional] 
**address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumberWebhookModel**](PhoneNumberWebhookModel.md) |  | [optional] 

## Example

```python
from boldsign.models.document_witness_webhook_model import DocumentWitnessWebhookModel

# TODO update the JSON string below
json = "{}"
# create an instance of DocumentWitnessWebhookModel from a JSON string
document_witness_webhook_model_instance = DocumentWitnessWebhookModel.from_json(json)
# print the JSON string representation of the object
print(DocumentWitnessWebhookModel.to_json())

# convert the object into a dict
document_witness_webhook_model_dict = document_witness_webhook_model_instance.to_dict()
# create an instance of DocumentWitnessWebhookModel from a dict
document_witness_webhook_model_from_dict = DocumentWitnessWebhookModel.from_dict(document_witness_webhook_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


