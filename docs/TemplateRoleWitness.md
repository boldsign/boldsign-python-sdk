# TemplateRoleWitness


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**email_address** | **str** |  | [optional] 
**phone_number** | [**PhoneNumber**](PhoneNumber.md) |  | [optional] 
**form_fields** | [**List[TemplateFormFields]**](TemplateFormFields.md) |  | [optional] 

## Example

```python
from boldsign.models.template_role_witness import TemplateRoleWitness

# TODO update the JSON string below
json = "{}"
# create an instance of TemplateRoleWitness from a JSON string
template_role_witness_instance = TemplateRoleWitness.from_json(json)
# print the JSON string representation of the object
print(TemplateRoleWitness.to_json())

# convert the object into a dict
template_role_witness_dict = template_role_witness_instance.to_dict()
# create an instance of TemplateRoleWitness from a dict
template_role_witness_from_dict = TemplateRoleWitness.from_dict(template_role_witness_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


