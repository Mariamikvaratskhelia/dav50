import os
import django
from django.test import Client
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'password_reset_project.settings')
django.setup()

client = Client()

# Test password reset request
def test_password_reset_request():
    data = {'email': 'test@example.com'}
    response = client.post('/api/auth/password-reset/', data=data, content_type='application/json')
    print('Password Reset Request:', response.status_code, response.json())

# Test OTP request
def test_otp_request():
    data = {'email': 'test@example.com'}
    response = client.post('/api/auth/password-reset-otp/', data=data, content_type='application/json')
    print('OTP Request:', response.status_code, response.json())

# Test password reset confirm
def test_password_reset_confirm():
    data = {
        'uid': 'MQ',  # base64 for 1
        'token': 'd8fpwc-ca3ccde30b7b2586cdc88328d414d974',
        'new_password': 'NewStrongPassword123'
    }
    response = client.post('/api/auth/password-reset-confirm/', data=data, content_type='application/json')
    print('Password Reset Confirm:', response.status_code, response.json())

# Test OTP confirm
def test_otp_confirm():
    data = {
        'email': 'test@example.com',
        'code': '756981',
        'new_password': 'NewStrongPassword123'
    }
    response = client.post('/api/auth/password-reset-otp-confirm/', data=data, content_type='application/json')
    print('OTP Confirm:', response.status_code, response.json())

if __name__ == '__main__':
    test_password_reset_request()
    test_otp_request()
    test_password_reset_confirm()
    test_otp_confirm()