from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoint for performing basic calculations.
    """
    result = 0.0 #Class variable for current result

    def get(self, request):
        """
        Retrieve the current result.
        """
        return Response({'result': self.result}, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Perform a calculation.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            try:
                if operation == 'add':
                    result = num1 + num2
                elif operation == 'subtract':
                    result = num1 - num2
                elif operation == 'multiply':
                    result = num1 * num2
                elif operation == 'divide':
                    if num2 == 0:
                        return Response({"error": "Cannot divide by zero."}, status=status.HTTP_400_BAD_REQUEST)
                    result = num1 / num2
                else:
                    return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

                serializer.validated_data['result'] = result
                calculation = serializer.save(result=result)
                self.result = result #Update current result
                return Response(CalculationSerializer(calculation).data, status=status.HTTP_201_CREATED)

            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """
        Clear the calculator state (reset result to 0.0).
        """
        self.result = 0.0
        return Response({'message': 'Calculator cleared.', 'result': self.result}, status=status.HTTP_200_OK)