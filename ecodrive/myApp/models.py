from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings


class RegisteredUser(AbstractUser):
    phone_number = models.CharField(max_length=15, unique=True, verbose_name="Номер телефону")

    def __str__(self):
        return self.username
    


class Transport(models.Model):
    
    TYPE_CHOICES = [
        ('scooter', 'Самокат'),
        ('bike', 'Велосипед'),
        ('hiroscutter', 'Гіроскутер'),
        ('monowheel', 'Моноколесо'),
        ('other', 'Інше'),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='vehicles'
    )

    title = models.CharField(max_length=100, verbose_name="Назва моделі")
    
    vehicle_type = models.CharField(
        max_length=20, 
        choices=TYPE_CHOICES, 
        default='scooter',
        verbose_name="Вид транспорту"
    )
    
    price_per_hour = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        verbose_name="Ціна за годину"
    )
    
    battery_capacity = models.IntegerField(verbose_name="Місткість акумулятора (mAh)")
    
    # upload_to='vehicles/' означає, що фото будуть зберігатися в папці media/vehicles/
    image = models.ImageField(
        upload_to='vehicles/', 
        null=True, 
        blank=True, 
        verbose_name="Фото"
    )

    map_url = models.URLField(max_length=500, blank=True, null=True)
    
    def __str__(self):
        return f"{self.title} ({self.get_vehicle_type_display()})"