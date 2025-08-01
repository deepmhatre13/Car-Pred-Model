from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import pandas as pd
import pickle
import os
from django.conf import settings
from .models import CarPrediction

# Load the trained model
model_path = os.path.join(settings.BASE_DIR, 'model', 'LinearRegressionModel.pkl')
with open(model_path, 'rb') as f:
    model = pickle.load(f)

#class HealthCheck(APIView):
 #   def get(self, request):
  #      return Response({"message": "Car Price Prediction API is Running!"})

class PredictPrice(APIView):
    def post(self, request):
        data = request.data

        if not data:
            return Response({"error": "No input data provided"}, status=400)

        try:
            input_df = pd.DataFrame([{
                'company': data.get('car_name'),
                'name': data.get('model'),
                'year': data.get('year'),
                'kms_driven': data.get('kms_driven'),
                'fuel_type': data.get('fuel_type')
            }])

            prediction = model.predict(input_df)[0]
            prediction = float(prediction)

            # Save prediction to DB
            CarPrediction.objects.create(
                car_name=data.get('car_name'),
                model=data.get('model'),
                year=data.get('year'),
                kms_driven=data.get('kms_driven'),
                fuel_type=data.get('fuel_type'),
                predicted_price=round(prediction)
            )

            return Response({
                'predicted_price': round(prediction),
                'car_details': data
            })

        except Exception as e:
            return Response({'error': str(e)}, status=500)
