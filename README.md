# BoldSign

Easily integrate BoldSign's e-signature features into your Python applications. This package simplifies sending documents for signature, embedding signing ceremonies, tracking document status, downloading signed documents, and managing e-signature workflows.

## Prerequisites

- Python 3.7+
- Free [developer account](https://boldsign.com/esignature-api/)

## Documentation

- [Official API documentation](https://developers.boldsign.com/)

## Installation & Usage

You can install this package by using the pip tool: 
```sh
pip install boldsign
```
(You may need to run pip with root permission: sudo pip install boldsign)

Then import the package:
```python
import boldsign
```

## Dependencies

This package requires the following dependencies to function properly. They will be installed automatically when you install the package:
 
- urllib3>=1.25.3 
- python-dateutil 
- pydantic>=2 
- typing-extensions>=4.7.1 

## Getting Started

Please follow the [installation procedure](#installation--usage) and then run the following:

```python

import boldsign

configuration = boldsign.Configuration(
    api_key = "***your_api_key***"
)

# Enter a context with an instance of the API client
with boldsign.ApiClient(configuration) as api_client:
    # Create an instance of the DocumentApi class
    document_api = boldsign.DocumentApi(api_client)

    # Define the signature field to be added to the document
    signatureField = boldsign.FormField(
        fieldType="Signature",  # Field type is Signature
        pageNumber=1,  # Specify the page number
        bounds=boldsign.Rectangle(x=100, y=100, width=100, height=50),  # Position and size of the signature field
    )

    # Define the signer with a name and email address
    signer = boldsign.DocumentSigner(
        name="David",  # Name of the signer
        emailAddress="david@example.com",  # Signer's email address
        signerType="Signer",  # Specify the signer type
        formFields=[signatureField]  # Assign the signature field to the signer
    )

    # Prepare the request body for sending the document for signature
    send_for_sign = boldsign.SendForSign(
        title="Agreement",  # Title of the document
        signers=[signer],  # List of signers
        files=["/documents/agreement.pdf"]  # Path to the document file to be signed
    )
    
    # Send the document for signature and capture the response
    api_response = document_api.send_document(send_for_sign=send_for_sign)
```

## Documentation for API Endpoints

All URIs are relative to *https://api.boldsign.com*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*BrandingApi* | [**brand_list**](docs/BrandingApi.md#brand_list) | **GET** /v1/brand/list | List all the brands.
*BrandingApi* | [**create_brand**](docs/BrandingApi.md#create_brand) | **POST** /v1/brand/create | Create the brand.
*BrandingApi* | [**delete_brand**](docs/BrandingApi.md#delete_brand) | **DELETE** /v1/brand/delete | Delete the brand.
*BrandingApi* | [**edit_brand**](docs/BrandingApi.md#edit_brand) | **POST** /v1/brand/edit | Edit the brand.
*BrandingApi* | [**get_brand**](docs/BrandingApi.md#get_brand) | **GET** /v1/brand/get | Get the specific brand details.
*BrandingApi* | [**reset_default_brand**](docs/BrandingApi.md#reset_default_brand) | **POST** /v1/brand/resetdefault | Reset default brand.
*ContactsApi* | [**contact_user_list**](docs/ContactsApi.md#contact_user_list) | **GET** /v1/contacts/list | List Contact document.
*ContactsApi* | [**create_contact**](docs/ContactsApi.md#create_contact) | **POST** /v1/contacts/create | Create the new Contact.
*ContactsApi* | [**delete_contacts**](docs/ContactsApi.md#delete_contacts) | **DELETE** /v1/contacts/delete | Deletes a contact.
*ContactsApi* | [**get_contact**](docs/ContactsApi.md#get_contact) | **GET** /v1/contacts/get | Get summary of the contact.
*ContactsApi* | [**update_contact**](docs/ContactsApi.md#update_contact) | **PUT** /v1/contacts/update | Update the contact.
*CustomFieldApi* | [**create_custom_field**](docs/CustomFieldApi.md#create_custom_field) | **POST** /v1/customField/create | Create the custom field.
*CustomFieldApi* | [**custom_fields_list**](docs/CustomFieldApi.md#custom_fields_list) | **GET** /v1/customField/list | List the custom fields respective to the brand id.
*CustomFieldApi* | [**delete_custom_field**](docs/CustomFieldApi.md#delete_custom_field) | **DELETE** /v1/customField/delete | Delete the custom field.
*CustomFieldApi* | [**edit_custom_field**](docs/CustomFieldApi.md#edit_custom_field) | **POST** /v1/customField/edit | Edit the custom field.
*CustomFieldApi* | [**embed_custom_field**](docs/CustomFieldApi.md#embed_custom_field) | **POST** /v1/customField/createEmbeddedCustomFieldUrl | Generates a URL for creating or modifying custom fields within your application&#39;s embedded Designer.
*DocumentApi* | [**add_authentication**](docs/DocumentApi.md#add_authentication) | **PATCH** /v1/document/addAuthentication | The add authentication to recipient.
*DocumentApi* | [**add_tag**](docs/DocumentApi.md#add_tag) | **PATCH** /v1/document/addTags | Add the Tags in Documents.
*DocumentApi* | [**behalf_documents**](docs/DocumentApi.md#behalf_documents) | **GET** /v1/document/behalfList | Gets the behalf documents.
*DocumentApi* | [**cancel_editing**](docs/DocumentApi.md#cancel_editing) | **POST** /v1/document/cancelEditing | Cancels editing for a document that is currently in edit-mode.
*DocumentApi* | [**change_access_code**](docs/DocumentApi.md#change_access_code) | **PATCH** /v1/document/changeAccessCode | Changes the access code for the given document signer.
*DocumentApi* | [**change_recipient**](docs/DocumentApi.md#change_recipient) | **PATCH** /v1/document/changeRecipient | Change recipient details of a document.
*DocumentApi* | [**create_embedded_document_clone_url**](docs/DocumentApi.md#create_embedded_document_clone_url) | **POST** /v1/document/createEmbeddedCloneUrl | Generates a URL to embeds Clone document process into your application.
*DocumentApi* | [**create_embedded_edit_url**](docs/DocumentApi.md#create_embedded_edit_url) | **POST** /v1/document/createEmbeddedEditUrl | Generates an embedded edit URL that allows the document editing process to be integrated into your application.
*DocumentApi* | [**create_embedded_request_url_document**](docs/DocumentApi.md#create_embedded_request_url_document) | **POST** /v1/document/createEmbeddedRequestUrl | Generates a send URL which embeds document sending process into your application.
*DocumentApi* | [**delete_document**](docs/DocumentApi.md#delete_document) | **DELETE** /v1/document/delete | Delete the document.
*DocumentApi* | [**delete_tag**](docs/DocumentApi.md#delete_tag) | **DELETE** /v1/document/deleteTags | Delete the Tags in Documents.
*DocumentApi* | [**download_attachment**](docs/DocumentApi.md#download_attachment) | **GET** /v1/document/downloadAttachment | Download the Attachment.
*DocumentApi* | [**download_audit_log**](docs/DocumentApi.md#download_audit_log) | **GET** /v1/document/downloadAuditLog | Download the audit trail document.
*DocumentApi* | [**download_document**](docs/DocumentApi.md#download_document) | **GET** /v1/document/download | Download the document.
*DocumentApi* | [**draft_send**](docs/DocumentApi.md#draft_send) | **POST** /v1/document/draftSend | Sends a draft-status document out for signature.
*DocumentApi* | [**edit_document**](docs/DocumentApi.md#edit_document) | **PUT** /v1/document/edit | Edit and updates an existing document.
*DocumentApi* | [**extend_expiry**](docs/DocumentApi.md#extend_expiry) | **PATCH** /v1/document/extendExpiry | Extends the expiration date of the document.
*DocumentApi* | [**get_properties**](docs/DocumentApi.md#get_properties) | **GET** /v1/document/properties | Get summary of the document.
*DocumentApi* | [**get_embedded_sign_link**](docs/DocumentApi.md#get_embedded_sign_link) | **GET** /v1/document/getEmbeddedSignLink | Get sign link for Embedded Sign.
*DocumentApi* | [**list_documents**](docs/DocumentApi.md#list_documents) | **GET** /v1/document/list | List user documents.
*DocumentApi* | [**prefill_fields**](docs/DocumentApi.md#prefill_fields) | **PATCH** /v1/document/prefillFields | Updates the value (prefill) of the fields in the document.
*DocumentApi* | [**remind_document**](docs/DocumentApi.md#remind_document) | **POST** /v1/document/remind | Send reminder to pending signers.
*DocumentApi* | [**remove_authentication**](docs/DocumentApi.md#remove_authentication) | **PATCH** /v1/document/RemoveAuthentication | Remove the access code for the given document signer.
*DocumentApi* | [**revoke_document**](docs/DocumentApi.md#revoke_document) | **POST** /v1/document/revoke | Revoke the document.
*DocumentApi* | [**send_document**](docs/DocumentApi.md#send_document) | **POST** /v1/document/send | Sends the document for sign.
*DocumentApi* | [**team_documents**](docs/DocumentApi.md#team_documents) | **GET** /v1/document/teamlist | Get user Team documents.
*GroupContactsApi* | [**create_group_contact**](docs/GroupContactsApi.md#create_group_contact) | **POST** /v1/contactGroups/create | Create a new Group Contact.
*GroupContactsApi* | [**delete_group_contact**](docs/GroupContactsApi.md#delete_group_contact) | **DELETE** /v1/contactGroups/delete | Deletes a Group Contact.
*GroupContactsApi* | [**get_group_contact**](docs/GroupContactsApi.md#get_group_contact) | **GET** /v1/contactGroups/get | Get Summary of the Group Contact.
*GroupContactsApi* | [**group_contact_list**](docs/GroupContactsApi.md#group_contact_list) | **GET** /v1/contactGroups/list | List Group Contacts.
*GroupContactsApi* | [**update_group_contact**](docs/GroupContactsApi.md#update_group_contact) | **PUT** /v1/contactGroups/update | Update the Group Contact.
*IdentityVerificationApi* | [**create_embedded_verification_url**](docs/IdentityVerificationApi.md#create_embedded_verification_url) | **POST** /v1/identityVerification/createEmbeddedVerificationUrl | Generate a URL that embeds manual ID verification for the specified document signer into your application.
*IdentityVerificationApi* | [**image**](docs/IdentityVerificationApi.md#image) | **POST** /v1/identityVerification/image | Retrieve the uploaded ID verification document or selfie image for the specified document signer using the file ID.
*IdentityVerificationApi* | [**report**](docs/IdentityVerificationApi.md#report) | **POST** /v1/identityVerification/report | Retrieve the ID verification report for the specified document signer.
*PlanApi* | [**api_credits_count**](docs/PlanApi.md#api_credits_count) | **GET** /v1/plan/apiCreditsCount | Gets the Api credits details.
*SenderIdentitiesApi* | [**create_sender_identities**](docs/SenderIdentitiesApi.md#create_sender_identities) | **POST** /v1/senderIdentities/create | Creates sender identity.
*SenderIdentitiesApi* | [**delete_sender_identities**](docs/SenderIdentitiesApi.md#delete_sender_identities) | **DELETE** /v1/senderIdentities/delete | Deletes sender identity.
*SenderIdentitiesApi* | [**get_sender_identity_properties**](docs/SenderIdentitiesApi.md#get_sender_identity_properties) | **GET** /v1/senderIdentities/properties | Gets sender identity by ID or email.
*SenderIdentitiesApi* | [**list_sender_identities**](docs/SenderIdentitiesApi.md#list_sender_identities) | **GET** /v1/senderIdentities/list | Lists sender identity.
*SenderIdentitiesApi* | [**re_request_sender_identities**](docs/SenderIdentitiesApi.md#re_request_sender_identities) | **POST** /v1/senderIdentities/rerequest | Rerequests denied sender identity.
*SenderIdentitiesApi* | [**resend_invitation_sender_identities**](docs/SenderIdentitiesApi.md#resend_invitation_sender_identities) | **POST** /v1/senderIdentities/resendInvitation | Resends sender identity invitation.
*SenderIdentitiesApi* | [**update_sender_identities**](docs/SenderIdentitiesApi.md#update_sender_identities) | **POST** /v1/senderIdentities/update | Updates sender identity.
*TeamsApi* | [**create_team**](docs/TeamsApi.md#create_team) | **POST** /v1/teams/create | Create Team.
*TeamsApi* | [**get_team**](docs/TeamsApi.md#get_team) | **GET** /v1/teams/get | Get Team details.
*TeamsApi* | [**list_teams**](docs/TeamsApi.md#list_teams) | **GET** /v1/teams/list | List Teams.
*TeamsApi* | [**update_team**](docs/TeamsApi.md#update_team) | **PUT** /v1/teams/update | Update Team.
*TemplateApi* | [**add_tag**](docs/TemplateApi.md#add_tag) | **PATCH** /v1/template/addTags | Add the Tags in Templates.
*TemplateApi* | [**create_embedded_preview_url**](docs/TemplateApi.md#create_embedded_preview_url) | **POST** /v1/template/createEmbeddedPreviewUrl | Generates a preview URL for a template to view it.
*TemplateApi* | [**create_embedded_request_url_template**](docs/TemplateApi.md#create_embedded_request_url_template) | **POST** /v1/template/createEmbeddedRequestUrl | Generates a send URL using a template which embeds document sending process into your application.
*TemplateApi* | [**create_embedded_template_clone_url**](docs/TemplateApi.md#create_embedded_template_clone_url) | **POST** /v1/template/createEmbeddedCloneUrl | Generates a URL to embeds Clone template process into your application.
*TemplateApi* | [**create_embedded_template_url**](docs/TemplateApi.md#create_embedded_template_url) | **POST** /v1/template/createEmbeddedTemplateUrl | Generates a create URL to embeds template create process into your application.
*TemplateApi* | [**create_template**](docs/TemplateApi.md#create_template) | **POST** /v1/template/create | Creates a new template.
*TemplateApi* | [**delete_template**](docs/TemplateApi.md#delete_template) | **DELETE** /v1/template/delete | Deletes a template.
*TemplateApi* | [**delete_tag**](docs/TemplateApi.md#delete_tag) | **DELETE** /v1/template/deleteTags | Delete the Tags in Templates.
*TemplateApi* | [**download**](docs/TemplateApi.md#download) | **GET** /v1/template/download | Download the template.
*TemplateApi* | [**edit_template**](docs/TemplateApi.md#edit_template) | **PUT** /v1/template/edit | Edit and updates an existing template.
*TemplateApi* | [**get_embedded_template_edit_url**](docs/TemplateApi.md#get_embedded_template_edit_url) | **POST** /v1/template/getEmbeddedTemplateEditUrl | Generates a edit URL to embeds template edit process into your application.
*TemplateApi* | [**get_properties**](docs/TemplateApi.md#get_properties) | **GET** /v1/template/properties | Get summary of the template.
*TemplateApi* | [**list_templates**](docs/TemplateApi.md#list_templates) | **GET** /v1/template/list | List all the templates.
*TemplateApi* | [**merge_and_send**](docs/TemplateApi.md#merge_and_send) | **POST** /v1/template/mergeAndSend | Send the document by merging multiple templates.
*TemplateApi* | [**merge_create_embedded_request_url_template**](docs/TemplateApi.md#merge_create_embedded_request_url_template) | **POST** /v1/template/mergeCreateEmbeddedRequestUrl | Generates a merge request URL using a template that combines document merging and sending processes into your application.
*TemplateApi* | [**send_using_template**](docs/TemplateApi.md#send_using_template) | **POST** /v1/template/send | Send a document for signature using a Template.
*TemplateApi* | [**share_template**](docs/TemplateApi.md#share_template) | **PATCH** /v1/template/share | Share a template with teams and manage permissions.
*UserApi* | [**cancel_invitation**](docs/UserApi.md#cancel_invitation) | **POST** /v1/users/cancelInvitation | Cancel the users invitation.
*UserApi* | [**change_team**](docs/UserApi.md#change_team) | **PUT** /v1/users/changeTeam | Change users to other team.
*UserApi* | [**create_user**](docs/UserApi.md#create_user) | **POST** /v1/users/create | Create the user.
*UserApi* | [**get_user**](docs/UserApi.md#get_user) | **GET** /v1/users/get | Get summary of the user.
*UserApi* | [**list_users**](docs/UserApi.md#list_users) | **GET** /v1/users/list | List user documents.
*UserApi* | [**resend_invitation**](docs/UserApi.md#resend_invitation) | **POST** /v1/users/resendInvitation | Resend the users invitation.
*UserApi* | [**update_meta_data**](docs/UserApi.md#update_meta_data) | **PUT** /v1/users/updateMetaData | Update new User meta data details.
*UserApi* | [**update_user**](docs/UserApi.md#update_user) | **PUT** /v1/users/update | Update new User role.


## Documentation For Models

 - [AccessCodeDetail](docs/AccessCodeDetail.md)
 - [AccessCodeDetails](docs/AccessCodeDetails.md)
 - [Added](docs/Added.md)
 - [Address](docs/Address.md)
 - [AttachmentInfo](docs/AttachmentInfo.md)
 - [AuditTrail](docs/AuditTrail.md)
 - [AuthenticationSettings](docs/AuthenticationSettings.md)
 - [Base64File](docs/Base64File.md)
 - [BehalfDocument](docs/BehalfDocument.md)
 - [BehalfDocumentRecords](docs/BehalfDocumentRecords.md)
 - [BehalfOf](docs/BehalfOf.md)
 - [BehalfOfWebhookModel](docs/BehalfOfWebhookModel.md)
 - [BillingViewModel](docs/BillingViewModel.md)
 - [BrandCreated](docs/BrandCreated.md)
 - [BrandCustomFieldDetails](docs/BrandCustomFieldDetails.md)
 - [BrandingMessage](docs/BrandingMessage.md)
 - [BrandingRecords](docs/BrandingRecords.md)
 - [ChangeRecipient](docs/ChangeRecipient.md)
 - [ChangeTeamRequest](docs/ChangeTeamRequest.md)
 - [CheckboxValidationSettings](docs/CheckboxValidationSettings.md)
 - [CollaborationSettings](docs/CollaborationSettings.md)
 - [ConditionalRule](docs/ConditionalRule.md)
 - [ContactCreated](docs/ContactCreated.md)
 - [ContactDetails](docs/ContactDetails.md)
 - [ContactPageDetails](docs/ContactPageDetails.md)
 - [ContactsDetails](docs/ContactsDetails.md)
 - [ContactsList](docs/ContactsList.md)
 - [CreateContactResponse](docs/CreateContactResponse.md)
 - [CreateGroupContactResponse](docs/CreateGroupContactResponse.md)
 - [CreateSenderIdentityRequest](docs/CreateSenderIdentityRequest.md)
 - [CreateTeamRequest](docs/CreateTeamRequest.md)
 - [CreateTemplateRequest](docs/CreateTemplateRequest.md)
 - [CreateUser](docs/CreateUser.md)
 - [Creators](docs/Creators.md)
 - [CurrencyFormatSettings](docs/CurrencyFormatSettings.md)
 - [CustomDomainSettings](docs/CustomDomainSettings.md)
 - [CustomFieldCollection](docs/CustomFieldCollection.md)
 - [CustomFieldMessage](docs/CustomFieldMessage.md)
 - [CustomFormField](docs/CustomFormField.md)
 - [CustomFormatSettings](docs/CustomFormatSettings.md)
 - [DeleteCustomFieldReply](docs/DeleteCustomFieldReply.md)
 - [Document](docs/Document.md)
 - [DocumentCC](docs/DocumentCC.md)
 - [DocumentCcDetails](docs/DocumentCcDetails.md)
 - [DocumentCcWebhookModel](docs/DocumentCcWebhookModel.md)
 - [DocumentCreated](docs/DocumentCreated.md)
 - [DocumentEdited](docs/DocumentEdited.md)
 - [DocumentEvent](docs/DocumentEvent.md)
 - [DocumentExpirySettings](docs/DocumentExpirySettings.md)
 - [DocumentFiles](docs/DocumentFiles.md)
 - [DocumentFormFields](docs/DocumentFormFields.md)
 - [DocumentGroupSignerWebhookModel](docs/DocumentGroupSignerWebhookModel.md)
 - [DocumentInfo](docs/DocumentInfo.md)
 - [DocumentProperties](docs/DocumentProperties.md)
 - [DocumentReassign](docs/DocumentReassign.md)
 - [DocumentRecords](docs/DocumentRecords.md)
 - [DocumentSender](docs/DocumentSender.md)
 - [DocumentSenderDetail](docs/DocumentSenderDetail.md)
 - [DocumentSigner](docs/DocumentSigner.md)
 - [DocumentSignerDetails](docs/DocumentSignerDetails.md)
 - [DocumentSignerWebhookModel](docs/DocumentSignerWebhookModel.md)
 - [DocumentTags](docs/DocumentTags.md)
 - [DocumentWitness](docs/DocumentWitness.md)
 - [DocumentWitnessDetails](docs/DocumentWitnessDetails.md)
 - [DocumentWitnessWebhookModel](docs/DocumentWitnessWebhookModel.md)
 - [DownloadImageRequest](docs/DownloadImageRequest.md)
 - [EditDocumentFile](docs/EditDocumentFile.md)
 - [EditDocumentJsonFile](docs/EditDocumentJsonFile.md)
 - [EditDocumentRequest](docs/EditDocumentRequest.md)
 - [EditDocumentSigner](docs/EditDocumentSigner.md)
 - [EditDocumentWitness](docs/EditDocumentWitness.md)
 - [EditDocumentWitnessSettings](docs/EditDocumentWitnessSettings.md)
 - [EditFormField](docs/EditFormField.md)
 - [EditSenderIdentityRequest](docs/EditSenderIdentityRequest.md)
 - [EditTemplateRequest](docs/EditTemplateRequest.md)
 - [EditableDateFieldSettings](docs/EditableDateFieldSettings.md)
 - [EmbeddedCloneDocumentJsonRequest](docs/EmbeddedCloneDocumentJsonRequest.md)
 - [EmbeddedCloneTemplateJsonRequest](docs/EmbeddedCloneTemplateJsonRequest.md)
 - [EmbeddedClonedDocument](docs/EmbeddedClonedDocument.md)
 - [EmbeddedClonedTemplate](docs/EmbeddedClonedTemplate.md)
 - [EmbeddedCreateTemplateRequest](docs/EmbeddedCreateTemplateRequest.md)
 - [EmbeddedCustomFieldCreated](docs/EmbeddedCustomFieldCreated.md)
 - [EmbeddedDocumentEditJsonRequest](docs/EmbeddedDocumentEditJsonRequest.md)
 - [EmbeddedDocumentEdited](docs/EmbeddedDocumentEdited.md)
 - [EmbeddedDocumentRequest](docs/EmbeddedDocumentRequest.md)
 - [EmbeddedFileDetails](docs/EmbeddedFileDetails.md)
 - [EmbeddedFileLink](docs/EmbeddedFileLink.md)
 - [EmbeddedMergeTemplateFormRequest](docs/EmbeddedMergeTemplateFormRequest.md)
 - [EmbeddedSendCreated](docs/EmbeddedSendCreated.md)
 - [EmbeddedSendTemplateFormRequest](docs/EmbeddedSendTemplateFormRequest.md)
 - [EmbeddedSigningLink](docs/EmbeddedSigningLink.md)
 - [EmbeddedTemplateCreated](docs/EmbeddedTemplateCreated.md)
 - [EmbeddedTemplateEditRequest](docs/EmbeddedTemplateEditRequest.md)
 - [EmbeddedTemplateEdited](docs/EmbeddedTemplateEdited.md)
 - [EmbeddedTemplatePreview](docs/EmbeddedTemplatePreview.md)
 - [EmbeddedTemplatePreviewJsonRequest](docs/EmbeddedTemplatePreviewJsonRequest.md)
 - [Error](docs/Error.md)
 - [ErrorResponse](docs/ErrorResponse.md)
 - [ErrorResult](docs/ErrorResult.md)
 - [ExistingFormField](docs/ExistingFormField.md)
 - [ExtendExpiry](docs/ExtendExpiry.md)
 - [FileInfo](docs/FileInfo.md)
 - [Font](docs/Font.md)
 - [FormField](docs/FormField.md)
 - [FormFieldPermission](docs/FormFieldPermission.md)
 - [FormFieldPermissionWebhookModel](docs/FormFieldPermissionWebhookModel.md)
 - [FormGroup](docs/FormGroup.md)
 - [FormulaFieldSettings](docs/FormulaFieldSettings.md)
 - [GetGroupContactDetails](docs/GetGroupContactDetails.md)
 - [GroupContact](docs/GroupContact.md)
 - [GroupContactDetails](docs/GroupContactDetails.md)
 - [GroupContactsList](docs/GroupContactsList.md)
 - [GroupOption](docs/GroupOption.md)
 - [GroupSigner](docs/GroupSigner.md)
 - [GroupSignerSettings](docs/GroupSignerSettings.md)
 - [GroupSignerSettingsWebhookModel](docs/GroupSignerSettingsWebhookModel.md)
 - [GroupUser](docs/GroupUser.md)
 - [IWebhookData](docs/IWebhookData.md)
 - [IdDocument](docs/IdDocument.md)
 - [IdReport](docs/IdReport.md)
 - [IdVerificationDetails](docs/IdVerificationDetails.md)
 - [IdVerificationSignerWebhookModel](docs/IdVerificationSignerWebhookModel.md)
 - [IdentityVerificationEvent](docs/IdentityVerificationEvent.md)
 - [IdentityVerificationSettings](docs/IdentityVerificationSettings.md)
 - [ImageInfo](docs/ImageInfo.md)
 - [KbaAuthenticationEvent](docs/KbaAuthenticationEvent.md)
 - [KbaDetails](docs/KbaDetails.md)
 - [KbaSettings](docs/KbaSettings.md)
 - [KbaSignerWebhookModel](docs/KbaSignerWebhookModel.md)
 - [MergeAndSendForSignForm](docs/MergeAndSendForSignForm.md)
 - [ModelDate](docs/ModelDate.md)
 - [ModificationDetails](docs/ModificationDetails.md)
 - [NotificationSettings](docs/NotificationSettings.md)
 - [NumberFormatSettings](docs/NumberFormatSettings.md)
 - [PageDetails](docs/PageDetails.md)
 - [PhoneNumber](docs/PhoneNumber.md)
 - [PhoneNumberWebhookModel](docs/PhoneNumberWebhookModel.md)
 - [PrefillField](docs/PrefillField.md)
 - [PrefillFieldRequest](docs/PrefillFieldRequest.md)
 - [RecipientChangeLog](docs/RecipientChangeLog.md)
 - [RecipientNotificationSettings](docs/RecipientNotificationSettings.md)
 - [Rectangle](docs/Rectangle.md)
 - [ReminderMessage](docs/ReminderMessage.md)
 - [ReminderSettings](docs/ReminderSettings.md)
 - [RemoveAuthentication](docs/RemoveAuthentication.md)
 - [Removed](docs/Removed.md)
 - [RevokeDocument](docs/RevokeDocument.md)
 - [Role](docs/Role.md)
 - [Roles](docs/Roles.md)
 - [SendForSign](docs/SendForSign.md)
 - [SendForSignFromTemplateForm](docs/SendForSignFromTemplateForm.md)
 - [SenderIdentityCreated](docs/SenderIdentityCreated.md)
 - [SenderIdentityCreator](docs/SenderIdentityCreator.md)
 - [SenderIdentityEvent](docs/SenderIdentityEvent.md)
 - [SenderIdentityList](docs/SenderIdentityList.md)
 - [SenderIdentityViewModel](docs/SenderIdentityViewModel.md)
 - [SignatureFrameSettings](docs/SignatureFrameSettings.md)
 - [SignerAuthenticationSettings](docs/SignerAuthenticationSettings.md)
 - [SignerAuthenticationWebhookModel](docs/SignerAuthenticationWebhookModel.md)
 - [Size](docs/Size.md)
 - [TeamCreated](docs/TeamCreated.md)
 - [TeamDocumentRecords](docs/TeamDocumentRecords.md)
 - [TeamListResponse](docs/TeamListResponse.md)
 - [TeamPageDetails](docs/TeamPageDetails.md)
 - [TeamResponse](docs/TeamResponse.md)
 - [TeamUpdateRequest](docs/TeamUpdateRequest.md)
 - [TeamUsers](docs/TeamUsers.md)
 - [Teams](docs/Teams.md)
 - [Template](docs/Template.md)
 - [TemplateCC](docs/TemplateCC.md)
 - [TemplateCcWebhookModel](docs/TemplateCcWebhookModel.md)
 - [TemplateCreated](docs/TemplateCreated.md)
 - [TemplateEvent](docs/TemplateEvent.md)
 - [TemplateFileChange](docs/TemplateFileChange.md)
 - [TemplateFileChangeForm](docs/TemplateFileChangeForm.md)
 - [TemplateFileChangeJson](docs/TemplateFileChangeJson.md)
 - [TemplateFiles](docs/TemplateFiles.md)
 - [TemplateFormFields](docs/TemplateFormFields.md)
 - [TemplateGroupSigner](docs/TemplateGroupSigner.md)
 - [TemplateGroupSignerWebhookModel](docs/TemplateGroupSignerWebhookModel.md)
 - [TemplateProperties](docs/TemplateProperties.md)
 - [TemplateRecords](docs/TemplateRecords.md)
 - [TemplateRole](docs/TemplateRole.md)
 - [TemplateRoleWitness](docs/TemplateRoleWitness.md)
 - [TemplateSender](docs/TemplateSender.md)
 - [TemplateSenderDetail](docs/TemplateSenderDetail.md)
 - [TemplateSenderDetails](docs/TemplateSenderDetails.md)
 - [TemplateShareErrorResponse](docs/TemplateShareErrorResponse.md)
 - [TemplateShareRequest](docs/TemplateShareRequest.md)
 - [TemplateSharedTemplateDetail](docs/TemplateSharedTemplateDetail.md)
 - [TemplateSharing](docs/TemplateSharing.md)
 - [TemplateSigner](docs/TemplateSigner.md)
 - [TemplateSignerDetails](docs/TemplateSignerDetails.md)
 - [TemplateTag](docs/TemplateTag.md)
 - [TemplateTeamShare](docs/TemplateTeamShare.md)
 - [TemplateTeamShareRequest](docs/TemplateTeamShareRequest.md)
 - [TemplateWitnessDetails](docs/TemplateWitnessDetails.md)
 - [TemplateWitnessWebhookModel](docs/TemplateWitnessWebhookModel.md)
 - [TextTagDefinition](docs/TextTagDefinition.md)
 - [TextTagOffset](docs/TextTagOffset.md)
 - [UpdateGroupContact](docs/UpdateGroupContact.md)
 - [UpdateUser](docs/UpdateUser.md)
 - [UpdateUserMetaData](docs/UpdateUserMetaData.md)
 - [UserPageDetails](docs/UserPageDetails.md)
 - [UserProperties](docs/UserProperties.md)
 - [UserRecords](docs/UserRecords.md)
 - [UsersDetails](docs/UsersDetails.md)
 - [Validation](docs/Validation.md)
 - [VerificationDataRequest](docs/VerificationDataRequest.md)
 - [ViewBrandDetails](docs/ViewBrandDetails.md)
 - [ViewCustomFieldDetails](docs/ViewCustomFieldDetails.md)
 - [WebhookActorDetails](docs/WebhookActorDetails.md)
 - [WebhookContext](docs/WebhookContext.md)
 - [WebhookEvent](docs/WebhookEvent.md)
 - [WebhookEventMetadata](docs/WebhookEventMetadata.md)
 - [WitnessSettings](docs/WitnessSettings.md)
 - [WitnessSettingsDetails](docs/WitnessSettingsDetails.md)
 - [WitnessSettingsWebhookModel](docs/WitnessSettingsWebhookModel.md)


<a id="documentation-for-authorization"></a>
## Documentation For Authorization


Authentication schemes defined for the API:
<a id="Bearer"></a>
### Bearer

- **Type**: API key
- **API key parameter name**: Authorization
- **Location**: HTTP header

<a id="X-API-KEY"></a>
### X-API-KEY

- **Type**: API key
- **API key parameter name**: X-API-KEY
- **Location**: HTTP header


## Author

support@boldsign.com


