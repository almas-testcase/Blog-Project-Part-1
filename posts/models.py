from django.db import models
from categories.models import Category
from author.models import Author

# Create your models here.
class Post(models.Model):
      title = models.CharField(max_length=50)
      content = models.TextField()
      category = models.ManyToManyField(Category) # ekta post e multiple category thakte pare abr ekta categoryr moddhe multiple post thakte pare.
      author = models.ForeignKey(Author,on_delete=models.CASCADE)    # one-to-many relationship e Foreign key use kora hy

      def __str__(self):
            return self.title