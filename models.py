from django.db import models

class CalculationHistory(models.Model):
    num1=models.FloatField()
    operator=models.CharField(max_length=10)
    num2=models.FloatField()
    result=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.num1}{self.operator}{self.num2}={self.result}"

