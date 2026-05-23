from django.db import models

# Create your models here.
class Article(models.Model):
    nom = models.CharField(max_length=200)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    mesure = models.CharField(max_length=200)
    stock = models.IntegerField(default=0, verbose_name="Quantité en stock")
    description = models.TextField()
    

    def __str__(self):
        return self.nom  # pour appeler la methode
