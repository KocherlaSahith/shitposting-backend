from django.urls import path
from . import views

urlpatterns = [
    path('images/', views.ImageListCreateView.as_view(), name='image-list'),
    path('images/<int:pk>/', views.ImageDetailView.as_view(), name='image-detail'),
    path('images/<int:pk>/like/', views.LikeImageView.as_view(), name='image-like'),
    path('images/<int:image_id>/comments/', views.CommentCreateView.as_view(), name='comment-create'),
]