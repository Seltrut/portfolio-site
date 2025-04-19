from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from taggit.managers import TaggableManager
from .constants import zodiac_signs

# Create your models here.
class Member(models.Model):
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)
    phone = models.IntegerField(null=True)
    joined_date = models.DateField(null=True)
    slug = models.SlugField(default='', null=False)

    def __str__(self):
        return f'{self.firstname} {self.lastname}'
    
class Item(models.Model):
    title = models.CharField(max_length=255)
    desc = models.CharField(max_length=1000)
    price = models.DecimalField(null=False, decimal_places=2, max_digits=6)
    slug = models.SlugField(default='', null=False)

    def __str__(self):
        return f'{self.title}: ${self.price}'
    

class UploadedImage(models.Model):
    image = models.ImageField(upload_to='uploads/')
    uploadDtTm = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user')
    # image = models.ImageField(upload_to=f'uploads/{user.name}')

## Horoscope models
class Horoscope(models.Model):
    horoscope_id = models.AutoField(primary_key=True)
    sign = models.CharField(max_length=20)
    today = models.CharField(max_length=1000)

    def __str__(self) -> str:
        return f'{self.sign}'

class HoroscopeHist(models.Model):
    horo_hist_id = models.IntegerField(primary_key=True)
    sign = models.CharField(max_length=20)
    date = models.DateField(auto_now_add=True)
    horoscope = models.CharField(max_length=1000)
    prompt = models.CharField(max_length=200, default='nothing')

    def __str__(self) -> str:
        return f'{self.sign}: {self.date}'
    
class UserDetails(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user')
    date_of_birth = models.DateField(null=False)
    ## What else is needed in user defails

# class MosaicDirections(models.Model):
#     is_paid = models.BooleanField(default=False)
#     paid_user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user', default=None)
    



# ## Forum models
# class ForumPost(models.Model):
#     post_id = models.IntegerField(primary_key=True)
#     title =  models.CharField(max_length=500)
#     author = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user')
#     likes = models.IntegerField(default=0)
#     date = models.DateTimeField(auto_now_add=True)
#     content = HTMLField(strip_unsafe=True)
#     parent_id = models.IntegerField()


# ## Non member features
# class Podcast(models.Model):
#     pod_id = models.IntegerField(primary_key=True)
#     title = models.CharField(max_length=500)
#     slug = models.SlugField(default='', null=False)
#     image = models.ImageField(upload_to=f'uploads/podcasts/')
#     desc = models.TextField()
#     tags = TaggableManager()

#     def __str__(self):
#         return f'{self.title}'
    
# class BlogPost(models):
#     post_id = models.IntegerField(primary_key=True)
#     approved = models.BooleanField(default=False)
#     post_text = models.CharField()

# class Contact(models):
#     contact_id = models.IntegerField(primary_key=True)
#     # This could also be a degree field could hold "Clinical Psychology PhD" or something
#     # title = models.TextChoices      
#     name = models.CharField(max_length=100)
#     organization = models.CharField(max_length=200) ## might want to make this a foreign key to the Organization class
#     desc = models.TextField()
#     slug = models.SlugField(default='', null=False)
#     email = models.EmailField()

#     def __str__(self):
#         return f'{self.name} ({self.organization})'
    

# ## Member Features
# class Organization(models):
#     org_id = models.IntegerField(primary_key=True)
#     name = models.CharField(max_length=100)
#     rating = mo
    # rating = models.FloatField(validators=[MinValueV])

#     pass

# class Review(models):
#     review_id = models.IntegerField(primary_key=True)
#     approved = models.BooleanField(default=False)
#     organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
#     date_time = models.DateTimeField(auto_now_add=True)
#     content = models.TextField()
#     interview = models.BooleanField(null=False, default=False)

class LegoBrick(models.Model):
    brick_id = models.AutoField(primary_key=True)
    rebrick_id = models.IntegerField(null=False)
    piece_id = models.IntegerField(null=False)
    name = models.TextField()
    hex_cd = models.CharField(max_length=6)
    lego_id = models.IntegerField()

## Is this thing Matie Approved
class Things(models.Model):
    thing_id = models.AutoField(primary_key=True)
    name = models.TextField(max_length=100, unique=True)
    description = models.TextField(max_length=1000, null=True, default=None)
    picture =  models.URLField(db_index=True, unique=True, blank=True)
    approved = models.BooleanField(default=None, null=True)
    slug = models.SlugField(default='', null=False)

    def __str__(self):
        return f'{self.name}'
    
class Ornament(models.Model):
    ornament_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, on_delete=models.CASCADE, db_column='user')
    name = models.CharField(max_length=255)
    desc = models.CharField(max_length=1000)
    last_used = models.DateField(auto_now_add=True)
    image = models.ImageField(upload_to='uploads/ornaments/', null=True)
    # tags = TaggableManager()