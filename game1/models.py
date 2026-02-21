from django.db import models

class Post(models.Model):
  Name = models.CharField(max_length=200)
  Describe = models.TextField()


def __str__(self):
  return self.Name

