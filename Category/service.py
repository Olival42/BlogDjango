from .models import CategoryModel

class CategoryService:
    
    @staticmethod
    def create_category(data):
        
        catetory = CategoryModel.objects.create(
            name = data.get('name')
        )
        
        return catetory
    
    @staticmethod
    def find_all_category():
        return CategoryModel.objects.all()
    
    @staticmethod
    def find_by_id_category(pk):
        try:
            return CategoryModel.objects.get(pk=pk)
        except CategoryModel.DoesNotExist:
            return None
        
    @staticmethod
    def delete_by_id_category_view(pk):
        try:
            category = CategoryModel.objects.get(pk=pk)
            category.delete()
            return True
        except CategoryModel.DoesNotExist:
            return False