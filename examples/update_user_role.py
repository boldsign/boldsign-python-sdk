import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import boldsign

configuration = boldsign.Configuration(
    api_key = os.getenv('BoldSignAPIKey'),
    host=os.getenv('BoldSignApiUrl')
)

with boldsign.ApiClient(configuration) as api_client:
    
    user_api = boldsign.UserApi(api_client)
    
    update_User = boldsign.UpdateUser(
        userId="USER_ID",  # Replace with your actual user ID
        userRole="Admin"
    )
    
    update_user_response = user_api.update_user(
        update_user=update_User
    )
    
    print(f"User successfully created")