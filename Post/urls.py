from django.urls import path
from .views import RegisterPostView, FindAllPostView, FindByIdPostView, DeleteByIdPostView, UpdatePostView

urlpatterns = [
    path('register/', RegisterPostView.as_view(), name="post_register"),
    path('findbyid/<int:pk>', FindByIdPostView.as_view(), name="post_find_by_id"),
    path('findAll/', FindAllPostView.as_view(), name="post_find_all"),
    path('deletebyid/<int:pk>', DeleteByIdPostView.as_view(), name="post_delete_by_id"),
    path('updatebyid/<int:pk>', UpdatePostView.as_view(), name="post_update_by_id")
]