from django.contrib.auth.base_user import BaseUserManager
from django.db import models
from django.contrib.auth.base_user import BaseUserManager
# Create your models here.
class UserManager(BaseUserManager):
   def create_user(self,phone,password-None, **extra_fields):
      if not phone:
         raise ValueError("phone Number is reuired")
      extra_fields.setdefault("is_staff",False)
      user=self.mode1(phone=phone,**extra_fields)
      user.set_unusable_password()
      user.save(using=self._db)
      return user
   def create_superuser(self,username,email=None,password=None, **extra_fields):
    extra_fields.setdefault("is_staff",True)
    extra_fields.setdefault("is_superuser",True)
    extra_fields.setdefault("is_active",True)
    if extra_fields.get("is_staff") is not True:
       raise ValueError("Superuser must have is_staff=True.")