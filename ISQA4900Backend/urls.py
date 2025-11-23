from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.conf.urls.static import static
from django.conf import settings
from django.views.static import serve
from api import views
from api.views import RegisterView


urlpatterns = [
    # ---------- ADMIN & AUTH ----------
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),  # login/logout from browsable API

    # ---------- JWT AUTH ----------
    path('api/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # ---------- USER REGISTRATION ----------
    path('api/register/', RegisterView.as_view(), name='auth_register'),

    # ---------- ARTIST ROUTES ----------
    path('api/artists/', views.artist_list, name='artist_list'),
    path('api/artists/<int:pk>/', views.artist_detail, name='artist_detail'),

    # ---------- ALBUM ROUTES ----------
    path('', views.album_list, name='album_list'),
    path('api/albums/<int:pk>/', views.album_detail, name='album_detail'),

    # ---------- REVIEW ROUTES ----------
    path('api/reviews/', views.review_list, name='review_list'),
    path('api/reviews/<int:pk>/', views.review_detail, name='review_detail'),

    # ---------- SAVED ALBUM ROUTES ----------
    path('api/saved-albums/', views.saved_albums, name='saved_albums'),

    # ---------- PROFILE ROUTES ----------
    path('api/profiles/', views.profile_list, name='profile_list'),
]


# ---------- STATIC & MEDIA SERVING ----------
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
else:
    urlpatterns += [
        re_path(r'^static/(?P<path>.*)$', serve, {'document_root': settings.STATIC_ROOT}),
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]
