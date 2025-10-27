from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()

    def test_serializer_valid_data(self):
        data = {'result': 10.5}  # Only result is needed
        serializer = CalculatorSerializer(instance=self.calculator, data=data) # Use the existing instance!
        self.assertTrue(serializer.is_valid()) # is_valid() must be called!
        serializer.save()

        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.result, 10.5)

    def test_serializer_invalid_data(self):
        data = {'result': 'abc'}
        serializer = CalculatorSerializer(instance=self.calculator, data=data) # Use the existing instance!
        self.assertFalse(serializer.is_valid()) # Must check is_valid
        self.assertIn('result', serializer.errors)