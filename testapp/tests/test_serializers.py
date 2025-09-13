from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'num1': 10.5,
            'num2': 5.2,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        validated_data = serializer.validated_data
        self.assertEqual(validated_data['num1'], 10.5)
        self.assertEqual(validated_data['num2'], 5.2)
        self.assertEqual(validated_data['operation'], 'add')

    def test_serializer_invalid_data_missing_fields(self):
        data = {
            'num1': 10.5,
            'num2': 5.2,
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0],
                         "Both num1, num2 and operation are required.")

    def test_serializer_invalid_data_divide_by_zero(self):
        data = {
            'num1': 10.5,
            'num2': 0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0],
                         "Cannot divide by zero.")