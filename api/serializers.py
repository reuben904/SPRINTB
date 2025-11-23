from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework.validators import UniqueValidator
from django.contrib.auth.password_validation import validate_password
from .models import Artist, Album, Review, SavedAlbum, Profile
from django.utils import timezone


# ---------- ARTIST SERIALIZER ----------
class ArtistSerializer(serializers.ModelSerializer):
    photo = serializers.ImageField(required=False)

    class Meta:
        model = Artist
        fields = ['id', 'first_name', 'last_name', 'birth_date', 'photo']


# ---------- ALBUM SERIALIZER ----------
class AlbumSerializer(serializers.ModelSerializer):
    album_image = serializers.ImageField(required=False)
    artist = ArtistSerializer(read_only=True)

    class Meta:
        model = Album
        fields = [
            'id',
            'name',
            'description',
            'year',
            'genre',
            'producer',
            'album_image',
            'submitted_date',
            'updated_submitted_date',
            'artist'
        ]


# ---------- REVIEW SERIALIZER ----------
class ReviewSerializer(serializers.ModelSerializer):
    albumName = serializers.CharField(source='album.name', read_only=True)
    userDisplayName = serializers.CharField(source='user.display_name', read_only=True)
    class Meta:
        model = Review
        fields = [
            'id',
            'title',
            'rating',
            'submitted_date',
            'updated_submitted_date',
            'album',
            'user',
            'albumName',
            'userDisplayName',
        ]


# ---------- SAVED ALBUM SERIALIZER ----------
class SavedAlbumSerializer(serializers.ModelSerializer):
    album = AlbumSerializer(read_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = SavedAlbum
        fields = ['id', 'user', 'album', 'saved_date']


# ---------- PROFILE SERIALIZER ----------
class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.IntegerField(source='user.id', read_only=True)

    class Meta:
        model = Profile
        fields = ['id', 'user', 'display_name', 'user_id']


# ---------- USER REGISTRATION SERIALIZER ----------
class RegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all())]
    )
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        validators=[validate_password]
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = [
            'username',
            'password',
            'password2',
            'email',
            'first_name',
            'last_name'
        ]
        extra_kwargs = {
            'first_name': {'required': True},
            'last_name': {'required': True},
            'password': {'write_only': True, 'min_length': 6},
            'password2': {'write_only': True, 'min_length': 6},
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {"password": "Password fields didn't match."}
            )
        return attrs

    def create(self, validated_data):
        user = User.objects.create(
            username=validated_data['username'],
            email=validated_data['email'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user
