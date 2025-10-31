from django.db import models

# Create your models here.

INSURANCE_PRODUCTS = [
    ('motor-cover', 'Bima Bamba® Motor Cover'),
    ('health-cover', 'Family Health Cover (Jamii Plus)'),
    ('private-motor', 'Motor Private Insurance'),
    ('travel-cover', 'Travel Insurance'),
    ('property-cover', 'Property Insurance'),
    ('marine-cover', 'Marine Insurance'),
]


class EmailForm(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    number = models.CharField(max_length=200)
    insurance_product = models.CharField( max_length=50, choices=INSURANCE_PRODUCTS)
    info = models.TextField()

    def __str__(self):
        return self.subject
