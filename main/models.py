from django.db import models

class Tovar(models.Model):
    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='tovars', null=True, blank=True)
    nomi = models.CharField(max_length=100)
    content = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)    
    rasm = models.ImageField(upload_to='tovar_images/', null=True, blank=True)  
    narxi = models.IntegerField(default=0)
    author = models.CharField(max_length=100, null=True, blank=True)


    def __str__(self):
        return self.nomi
    
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name