from django.urls import path

from . import views

app_name = "users"
urlpatterns = [
    path("profile/", views.profile, name="user_profile"),
    path("dev-auto-login/", views.enable_dev_auto_login, name="enable_dev_auto_login"),
]
