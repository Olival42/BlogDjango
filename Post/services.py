from .models import PostModel

class PostService:
    
    @staticmethod
    def create_post(data):
        post = PostModel.objects.create(
            **data
        )
        return post
    
    @staticmethod
    def find_all_post():
        return PostModel.objects.all()
    
    @staticmethod
    def find_by_id_post(pk):
        try:
            return PostModel.objects.get(pk=pk)
        except PostModel.DoesNotExist:
            return None
        
    @staticmethod
    def delete_by_id(pk):
        try:
            post = PostModel.objects.get(pk=pk)
            post.delete()
            return True
        except PostModel.DoesNotExist:
            return False
        
    @staticmethod
    def update_by_id(pk, data):
        try:
            post = PostModel.objects.get(pk=pk)
            for attr, value in data.items():
                setattr(post, attr, value)
            post.save()
            return post
        except PostModel.DoesNotExist:
            return None
