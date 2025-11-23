from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone

# Create your models here.

class Artist(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50, null=True, blank=True)
    birth_date = models.DateField(null=True, blank=True) # allowing blank in case artist birthdate is unknown
    photo = models.ImageField(upload_to="artist_pictures/", null=True, blank=True) # allowing no photo in case there are none // saved to 'artist_pictures/'

    def __str__(self):
        return self.first_name + " " + self.last_name


class Album(models.Model):
    name = models.CharField(max_length=50) # album name
    producer = models.CharField(max_length=50) # producer name // NOT THE ARTIST NAME
    genre = models.CharField(max_length=50) #genre of album
    year = models.IntegerField(blank=False, null=False) # published year for the album
    description = models.TextField(blank=False, null=False) # description of album
    submitted_date = models.DateTimeField(auto_now_add=True) # submitted album date
    updated_submitted_date = models.DateTimeField(auto_now=True) # updated submitted album date, for when edits are made
    album_image = models.ImageField(upload_to="album_pictures/", null=True, blank=True) # album image // to be uploaded to 'album_pictures/'
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="album") # foreign key for the artist of the album

    class Meta:
        ordering = ['-submitted_date'] # ordering by submitted date (for now)

    def __str__(self):
        return f'{self.name}  ({self.year})' # call for the album name and publish year

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE) # default Django model for Users
    display_name = models.CharField(max_length=50) # added a display name for reviews

    def __str__(self):
        return f'{self.display_name}'

class Review(models.Model):
    title = models.CharField(max_length=100, blank=True) # review title
    rating = models.PositiveSmallIntegerField(default=5, validators=[MinValueValidator(1), MaxValueValidator(5)]) # rating system 1-5 as min and max
    submitted_date = models.DateTimeField(auto_now_add=True) # submitted review date
    updated_submitted_date = models.DateTimeField(auto_now=True) # updated review date
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='reviews') # call for the album being reviewed
    user = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='reviews') # call for the user's display name

    def __str__(self):
        return f"{self.title or 'Review'} - {self.rating}/5"

class SavedAlbum(models.Model):
    saved_date = models.DateTimeField(auto_now_add=True) # date the user saved an album
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='saved_by') # call for the album being saved
    user = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='saved_albums') # call for the user who is saving the album

    class Meta:
        unique_together = ('user', 'album') # making sure the user can't save the same album twice