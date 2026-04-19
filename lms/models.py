from django.db import models

class User(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=10)

class Course(models.Model):
    title = models.CharField(max_length=200)
    youtube_link = models.URLField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)