from django.db import models
class About(models.Model):
    title=models.CharField(max_length=200,default='About Me')
    description=models.TextField()
    image=models.ImageField(upload_to='pics',blank=True,null=True)
    def __str__(self):
        return self.title
class Contact(models.Model):
    platform=models.CharField(max_length=200)
    link=models.URLField()
    def __str__(self):
        return self.platform
class Skill(models.Model):
    name=models.CharField(max_length=200)
    level=models.CharField(max_length=200,blank=True,null=True)
    def __str__(self):
        return self.name
class Resume(models.Model):
    title=models.CharField(max_length=200,default='MY RESUME')
    file=models.FileField(upload_to='resume',blank=True,null=True)