from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')

    def test_get_endpoint(self):
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_endpoint_add_positive_floats(self):
        data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': 'add'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 15.7)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 15.7)

    def test_post_endpoint_add_positive_and_negative_floats(self):
        data = {
            'num1': 7.3,
            'num2': -2.1,
            'operation': 'add'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.2)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.2)

    def test_post_endpoint_reject_non_numeric_input(self):
        data = {
            'num1': 'abc',
            'num2': 5.0,
            'operation': 'add'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_reject_overflowing_floats(self):
        data = {
            'num1': 1.7976931348623157E308,
            'num2': 1.7976931348623157E308,
            'operation': 'add'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_subtract_positive_floats(self):
        data = {
            'num1': 10.5,
            'num2': 5.25,
            'operation': 'subtract'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.25)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.25)

    def test_post_endpoint_subtract_negative_floats(self):
        data = {
            'num1': -10.5,
            'num2': -5.25,
            'operation': 'subtract'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.25)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, -5.25)

    def test_post_endpoint_subtract_invalid_input(self):
        data = {
            'num1': 'abc',
            'num2': 5.25,
            'operation': 'subtract'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiply_positive_floats(self):
        data = {
            'num1': 2.5,
            'num2': 4.0,
            'operation': 'multiply'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 10.0)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 10.0)

    def test_post_endpoint_multiply_positive_negative_floats(self):
        data = {
            'num1': 3.2,
            'num2': -2.0,
            'operation': 'multiply'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -6.4)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, -6.4)

    def test_post_endpoint_multiply_invalid_input(self):
        data = {
            'num1': 'abc',
            'num2': 5.0,
            'operation': 'multiply'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiply_overflow(self):
        data = {
            'num1': 1.7976931348623157e+309,
            'num2': 2.0,
            'operation': 'multiply'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_divide_positive_floats(self):
        data = {
            'num1': 10.0,
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 5.0)

    def test_post_endpoint_divide_negative_positive_floats(self):
        data = {
            'num1': -15.0,
            'num2': 3.0,
            'operation': 'divide'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], -5.0)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, -5.0)

    def test_post_endpoint_divide_by_zero(self):
        data = {
            'num1': 5.0,
            'num2': 0.0,
            'operation': 'divide'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_divide_invalid_input(self):
        data = {
            'num1': 'abc',
            'num2': 2.0,
            'operation': 'divide'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)
        
    def test_delete_endpoint(self):
        
        add_data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': 'add'
        }
        add_response = self.client.post(self.calculate_url, add_data, format='json')
        self.assertEqual(add_response.status_code, status.HTTP_201_CREATED)
        
        response = self.client.delete(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0) # Verify the class variable is reset
        
        get_response = self.client.get(self.calculate_url)
        self.assertEqual(get_response.status_code, status.HTTP_200_OK)
        self.assertEqual(get_response.data['result'], 0.0)