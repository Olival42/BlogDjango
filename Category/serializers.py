from rest_framework import serializers
from .models import CategoryModel

class CategorySerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        required=True,
        allow_blank=False,
        error_messages={
            "required":"O nome da categoria é obrigatório",
            "blank": "O nome da categoria é obrigatório"
        } 
    )
    
    class Meta:
        model = CategoryModel
        fields = ['id', 'name']