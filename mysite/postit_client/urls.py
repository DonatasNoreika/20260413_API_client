from django.urls import path
from . import views

urlpatterns = [
    path('', views.posts, name="posts"),
    path('posts/<int:post_pk>/', views.post, name="post"),
]
