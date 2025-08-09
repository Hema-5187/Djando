from django.db import models
from django.utils import timezone

# Create your models here.
class ChaiVariety(models.Model):
    CHAI_TYPE_CHOICES = [
        ('masala', 'Masala Chai'),
        ('ginger', 'Ginger Chai'),
        ('cardamom', 'Cardamom Chai'),
        ('plain', 'Plain Chai'),
        ('milk', 'Milk Chai'),
        ('green', 'Green Chai'),
        ('iced', 'Iced Chai'),
        ('herbal', 'Herbal Chai'),
    ]
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='chai_images/')
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=20, choices=CHAI_TYPE_CHOICES,)

