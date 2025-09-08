from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField
from Category.models import CategoryModel

# Create your models here.
class PostModel(models.Model):
    title = models.CharField(
        max_length=200,
        blank=False
    )
    
    content = RichTextUploadingField(blank=False)
    image = models.ImageField(upload_to='posts/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    updated_at = models.DateTimeField(auto_now=True)
    
    category = models.ForeignKey(CategoryModel, on_delete=models.CASCADE, related_name="posts")