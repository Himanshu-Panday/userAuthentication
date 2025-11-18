from django.urls import path
from .views import register_view, login_view, profile_detail, profile_update, profile_partial_update

urlpatterns = [
    path('register/', register_view),
    path('login/', login_view),
    path('profile/', profile_detail),
    path('profile/update/', profile_update),
    path('profile/partial-update/', profile_partial_update),
]
