from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    telefon_raqami = models.CharField(max_length=13)
    tugilgan_sana = models.DateField()

    def __str__(self):
        return self.username

class Xarajat(models.Model):
    class CategoryChoise(models.TextChoices):
        OZIQ_OVQAT = 'oziq_ovqat' , 'Oziq-ovqat'
        TRANSPORT = 'transport' , 'Transport'
        XARID = 'xarid' , 'Xarid'
        TALIM = 'talim' , 'Ta\'lim'
        KONGILOCHAR = 'kongilochar' , 'Ko\'ngilochar'
        SOGLIQ = 'sogliq' , 'Sog\'liq'
        BOSHQA = 'boshqa' , 'Boshqa'

    nomi = models.CharField(max_length=100)
    summa = models.DecimalField(max_digits=20, decimal_places=2)
    kategoriya = models.CharField(max_length=50 , choices=CategoryChoise , default=CategoryChoise.BOSHQA)
    izoh = models.TextField()
    sana = models.DateField()
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)
    foydalanuvchi = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
