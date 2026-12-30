import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import boldsign

configuration = boldsign.Configuration(
    api_key = os.getenv('BoldSignAPIKey'),
    host=os.getenv('BoldSignApiUrl')
)

with boldsign.ApiClient(configuration) as api_client:
    
    document_api = boldsign.DocumentApi(api_client)
    
    download_audit_log_response = document_api.download_audit_log(
        document_id="DOCUMENT_ID"
    )
    
    print(f"Successfully audit trail downloaded: {download_audit_log_response}")