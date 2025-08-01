from django.db import models

class CarPrediction(models.Model):
    car_name = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    kms_driven = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    predicted_price = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.car_name} {self.model} ({self.year})"
