from django.db import models

# Create your models here.


class Employee(models.Model):
    empno  = models.IntegerField(primary_key=True)  # Primary key, no need for unique=True
    ename  = models.CharField(max_length=50)        # Name with max length restriction
    salary = models.FloatField() 
