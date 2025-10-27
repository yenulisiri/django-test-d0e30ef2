from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create() # Ensure a calculator instance exists

    def test_calculator_methods(self):
        self.assertEqual(self.calculator.add(2, 3), 5)
        self.assertEqual(self.calculator.subtract(5, 2), 3)
        self.assertEqual(self.calculator.multiply(2, 3), 6)
        self.assertEqual(self.calculator.divide(6, 2), 3)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(5, 0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result(self):
        self.assertEqual(self.calculator.get_result(), 0.0)
        self.calculator.result = 10.5
        self.calculator.save() # Save is CRITICAL
        self.assertEqual(self.calculator.get_result(), 10.5)

    def test_clear(self):
        self.calculator.result = 5.0
        self.calculator.save()
        self.assertEqual(self.calculator.clear(), 0.0)
        self.assertEqual(self.calculator.result, 0.0) # Verify the model's state after clear()