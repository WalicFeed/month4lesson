from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Category name")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Car(models.Model):
    title_car = models.CharField(max_length=100, verbose_name="Name of your car")
    owner = models.CharField(max_length=100, verbose_name="Owner of your car")
    categories = models.ManyToManyField(Category, verbose_name="Category of your car", null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title_car} - {self.owner}: {", ".join([i.name for i in self.categories.all()])}"
    
class NumberCar(models.Model):
    select_car = models.OneToOneField(Car, on_delete=models.CASCADE, verbose_name="Select your car", related_name="number")
    number = models.CharField(max_length=100, verbose_name="Number of your car", default="0_kg____")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.select_car} - {self.number}"
    
class Review_car(models.Model):
    select_car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Select your car", related_name="reviews")
    MARK = (
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
    )
    mark = models.CharField(max_length=100, choices=MARK, verbose_name="Mark of your car")
    text_review = models.TextField(verbose_name="Review of your car", blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.select_car} - {self.mark}"