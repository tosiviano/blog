from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'home'),
    path(" post/<int:pk>/", views.blog_detail, name='blog_detail'),
    path('category/<category>', views.category, name='blog_category'),
]