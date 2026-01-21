from django.db import models

# Create your models here.
class Taom(models.Model):
    name=models.CharField(max_length=20)
    category=models.CharField(max_length=20)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField(null=True, blank=True, verbose_name="Taom haqida")
    image = models.ImageField(upload_to='taomlar/', null=True, blank=True, verbose_name="Rasmi")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan vaqti")
    is_available = models.BooleanField(default=True, verbose_name="Mavjudmi?")
    def __str__(self):
        return self.name