from django.db import models

# Create your models here.
class logins(models.Model):
    U_name = models.CharField(max_length =100)
    U_email = models.EmailField()
    U_password = models.CharField()

