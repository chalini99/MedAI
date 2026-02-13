import requests
import json
import time

print('Testing the complete upload → analyze → navigate flow...')
print('=' * 60)

# Simulate file upload
with open('sample_lab_report.txt', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://127.0.0.1:8000/upload', files=files)
    
    if response.status_code == 200:
        report = response.json()
        report_id = report.get('id')
        print(f'✓ Upload successful')
        print(f'✓ Report ID: {report_id}')
        print(f'✓ Report Name: {report.get("filename")}')
        print(f'✓ Risk Level: {report.get("risk_level")}')
        
        # Now test fetching the report
        time.sleep(0.5)
        fetch_response = requests.get(f'http://127.0.0.1:8000/reports/{report_id}')
        
        if fetch_response.status_code == 200:
            fetched_report = fetch_response.json()
            print(f'\n✓ Report fetch successful')
            print(f'✓ Summary: {fetched_report.get("summary")}')
            print(f'✓ Parameters found: {len(fetched_report.get("parameters", []))}')
            print(f'✓ Recommendations: {len(fetched_report.get("recommendations", []))}')
            
            print(f'\n✓ FLOW COMPLETE:')
            print(f'  1. Upload → /upload endpoint')
            print(f'  2. Get report ID: {report_id}')
            print(f'  3. Navigate to: /reports/{report_id}')
            print(f'  4. Fetch and display: GET /reports/{report_id}')
        else:
            print(f'✗ Failed to fetch report: {fetch_response.status_code}')
    else:
        print(f'✗ Upload failed: {response.status_code}')
