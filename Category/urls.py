from django.urls import path
from .views import RegisterCategoryView, FindByIdCategoryView, FindAllCategoryView, DeleteByIdCategoryView

urlpatterns = [
    path('register/', RegisterCategoryView.as_view(), name="category_register"),
    path('findbyid/<int:pk>', FindByIdCategoryView.as_view(), name="category_find_by_id"),
    path('findAll/', FindAllCategoryView.as_view(), name="category_find_all"),
    path('deletbyid/<int:pk>', DeleteByIdCategoryView.as_view(), name="category_delete_by_id"),
]