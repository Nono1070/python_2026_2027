from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('signup/', views.UserSignUpView.as_view(), name='user-signup'),
    path('profile/', views.profile, name='user-profile'),
    path('profile/<int:pk>/', views.UserUpdateView.as_view(), name='user-update'),
    path('profile/delete/<int:pk>/', views.delete, name='user-delete'),
]