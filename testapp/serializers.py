from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operation', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Check that num1 and num2 are present, and perform division by zero check.
        """
        if 'num1' not in data or 'num2' not in data or 'operation' not in data:
            raise serializers.ValidationError("Both num1, num2 and operation are required.")

        if data['operation'] == 'divide' and data['num2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data