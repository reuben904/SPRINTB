from django.contrib import admin
from .models import Artist, Album, Profile, Review, SavedAlbum

# Register your models here.

class AlbumList(admin.ModelAdmin):
    list_display = ('name', 'artist', 'genre','submitted_date', 'updated_submitted_date', 'album_image')
    list_filter = ('name', 'artist', 'genre')
    search_fields = ('name', 'artist', 'genre')
    ordering = ['-submitted_date']

class ArtistList(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'birth_date', 'photo')
    list_filter = ('first_name', 'last_name')
    search_fields = ('first_name', 'last_name')
    ordering = ['first_name']

class ReviewList(admin.ModelAdmin):
    list_display = ('album', 'user','title', 'rating', 'submitted_date')
    list_filter = ('album', 'user', 'rating')
    search_fields = ('album', 'user', 'title')
    ordering = ['-submitted_date']

class SavedAlbumList(admin.ModelAdmin):
    list_display = ('album', 'saved_date')
    list_filter = ('album', 'saved_date')
    search_fields = ('album', 'saved_date')
    ordering = ['-saved_date']

admin.site.register(Album, AlbumList)
admin.site.register(Artist, ArtistList)
admin.site.register(Review, ReviewList)
admin.site.register(SavedAlbum, SavedAlbumList)
admin.site.register(Profile)
