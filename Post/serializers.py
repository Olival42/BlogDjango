from rest_framework import serializers
from Category.models import CategoryModel
from .models import PostModel

class PostSerializer(serializers.ModelSerializer):
    title = serializers.CharField()
    content = serializers.CharField()
    image = serializers.ImageField(required=False)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=CategoryModel.objects.all(),
        source='category'
    )

    class Meta:
        model = PostModel
        fields = ['id', 'title', 'content', 'image', 'category_id', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def __init__(self, *args, **kwargs):
        is_update = kwargs.pop('is_update', False)
        super().__init__(*args, **kwargs)

        if is_update:
            for field in self.fields.values():
                field.required = False