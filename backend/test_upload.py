"""
Test script to verify upload endpoint works
Run: python test_upload.py
"""
import requests
import io

# Create a test file
test_content = b"Test medical report content"
files = {'file': ('test_report.txt', io.BytesIO(test_content), 'text/plain')}

# Test upload
url = "http://127.0.0.1:8000/api/v1/reports/upload"
response = requests.post(url, files=files)

print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}")

if response.status_code == 200:
    print("✓ Upload endpoint working!")
else:
    print("✗ Upload failed!")
