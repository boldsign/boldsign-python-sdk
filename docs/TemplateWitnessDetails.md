# TemplateWitnessDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumber**](PhoneNumber.md) |  | [optional] 

## Example

```python
from boldsign.models.template_witness_details import TemplateWitnessDetails

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateWitnessDetails from a JSON string
template_witness_details_instance = TemplateWitnessDetails.from_json(json)
# print the JSON string representation of the object
print(TemplateWitnessDetails.to_json())

# convert the object into a dict
template_witness_details_dict = template_witness_details_instance.to_dict()
# create an instance of TemplateWitnessDetails from a dict
template_witness_details_from_dict = TemplateWitnessDetails.from_dict(template_witness_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


