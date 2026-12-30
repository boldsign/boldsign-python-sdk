import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import boldsign

configuration = boldsign.Configuration(
    api_key = os.getenv('BoldSignAPIKey'),
    host=os.getenv('BoldSignApiUrl')
)

with boldsign.ApiClient(configuration) as api_client:

    contacts_api = boldsign.ContactsApi(api_client)

    ContactDetails = boldsign.ContactDetails(
        email="hankwhite@cubeflakes.com",
        name="HankWhite",
        phoneNumber= boldsign.PhoneNumber(
            countryCode="+91",
            number="8807799763"
        ),
        jobTitle= "Developer",
        companyName="Test"
    )

    updateContactResponse = contacts_api.update_contact(
        id="CONTACT_ID",
        contact_details=ContactDetails
    )