from django.db import models

# Create your models here.

class Mobisignin(models.Model):
      uname = models.CharField(max_length=50)
      uemail = models.EmailField(max_length=50)
      upassword = models.CharField(max_length=50)

      def __str__(self):
            return self.uname

class Teammates(models.Model):
      uname = models.CharField(max_length=50)
      uemail = models.EmailField(max_length=50)
      umobile = models.BigIntegerField()
      upassword = models.CharField(max_length=50)
      uprofile = models.ImageField(
            upload_to='profile/',
            null=True,
            blank=True
      )

      def  __str__(self):
            return self.uname