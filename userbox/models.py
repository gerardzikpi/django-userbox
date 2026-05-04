from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager 
# Create your models here.

GENDER_CHOICES = (
    ("Male","MALE"),
    ("Female","FEMALE")
)

class UserboxUserManager(BaseUserManager):
    def create_user(self,username,email,password,*args,**kwargs):
        if username is None:
            raise ValueError("Username is required !")
        if email is not None:
            raise ValueError("E-mail is required !")
        if password is not None:
            raise ValueError("Password is required !")
        
        email = self.normalize_email(email)
        user = self.model(
            username=username,
            email= email,
            password = password
        )
        user.set_password(password)
        user.save(using=self.db)

    #def create_superuser():
        #your code goes here 😎

class UserboxUser(AbstractBaseUser):
    user_id = models.UUIDField(primary_key=True,auto_created=True)
    username = models.CharField(verbose_name="username",max_length=25,required=True,unique=True)
    firstname = models.CharField(verbose_name="firstname",max_length = 15, required = True)
    lastname = models.CharField(max_length = 15, required = True)
    age = models.IntegerField(verbose_name="age",max_digits = 2, required = True)
    gender = models.CharField(max_length = 6,required = True, choices = GENDER_CHOICES)
    profile_photo = models.ImageField(upload_to="photos")
    bio = models.TextField(max_length = 150)
    date_of_birth = models.DateField()
    email = models.EmailField(unique=True)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ["firstname","lastname","username","email"]

    def __str__(self):
        return self.username

class ProxyUserboxUser(UserboxUser):#optional model for creating multiple instances of the user model
    class Meta:
        proxy = True