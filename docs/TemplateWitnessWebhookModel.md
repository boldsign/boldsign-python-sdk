# TemplateWitnessWebhookModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumberWebhookModel**](PhoneNumberWebhookModel.md) |  | [optional] 

## Example

```python
from boldsign.models.template_witness_webhook_model import TemplateWitnessWebhookModel

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateWitnessWebhookModel from a JSON string
template_witness_webhook_model_instance = TemplateWitnessWebhookModel.from_json(json)
# print the JSON string representation of the object
print(TemplateWitnessWebhookModel.to_json())

# convert the object into a dict
template_witness_webhook_model_dict = template_witness_webhook_model_instance.to_dict()
# create an instance of TemplateWitnessWebhookModel from a dict
template_witness_webhook_model_from_dict = TemplateWitnessWebhookModel.from_dict(template_witness_webhook_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


