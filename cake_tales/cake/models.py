from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=25)
    class Meta:
        verbose_name = 'Categories'
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

class Weight(models.Model):
    name = models.CharField(max_length=25)
    class Meta:
        verbose_name = 'Weights'
        verbose_name_plural = 'Weights'

    def __str__(self):
        return self.name

class Shape(models.Model):
    name = models.CharField(max_length=25)
    class Meta:
        verbose_name = 'Shapes'
        verbose_name_plural = 'Shapes'

    def __str__(self):
        return self.name

class Cake(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()
    photo = models.ImageField(upload_to='cake-images')
    category = models.ForeignKey('Category',on_delete=models.PROTECT)
    weight = models.ForeignKey('Weight',on_delete=models.PROTECT)
    shape = models.ForeignKey('Shape',on_delete=models.PROTECT)
    price = models.FloatField()

    class Meta:
        verbose_name = 'Cakes'
        verbose_name_plural = 'Cakes'

    def __str__(self):
        return self.name