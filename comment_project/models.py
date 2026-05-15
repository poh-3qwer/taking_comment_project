from django.db import models


class Products(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(decimal_places=2, max_digits=3)

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "Products"

class Comments(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE, related_name='product')
    author = models.CharField(max_length=60)
    comment_text = models.TextField()
    rating = models.IntegerField()

    class Meta:
        verbose_name = "Comment"
        verbose_name_plural = "Comments"