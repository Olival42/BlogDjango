from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import CategorySerializer
from .service import CategoryService
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework.decorators import api_view

# Create your views here.
class RegisterCategoryView(APIView):
    @swagger_auto_schema(
        operation_summary="Registrar uma nova categoria",
        operation_description="Cria uma nova categoria no banco de dados. O campo 'name' é obrigatório.",
        request_body=CategorySerializer,
        responses={
            201: CategorySerializer,
            400: "Erro de validação"
        },
        tags=["Category"]
    )
    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            category = CategoryService.create_category(serializer.validated_data)
            serializer_response = CategorySerializer(category)
            return Response(serializer_response.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FindAllCategoryView(APIView):
    @swagger_auto_schema(
        operation_summary="Listar todas as categorias",
        operation_description="Retorna todas as categorias cadastradas no sistema.",
        responses={200: CategorySerializer(many=True)},
        tags=["Category"]
    )
    def get(self, request):
        categories = CategoryService.find_all_category()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class FindByIdCategoryView(APIView):
    @swagger_auto_schema(
        operation_summary="Lista uma categoria pelo ID",
        operation_description="Retorna uma categoria cadastrada no sistema pelo seu ID.",
        responses={
            200: CategorySerializer,
            404: "Categoria não encontrada"
        },
        tags=["Category"]
    )
    def get(self, request, pk):
        category = CategoryService.find_by_id_category(pk)
        if not category:
            return Response({"error": "Categoria não encontrada"}, status=status.HTTP_404_NOT_FOUND)
        serializer = CategorySerializer(category)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class DeleteByIdCategoryView(APIView):
    @swagger_auto_schema(
        operation_summary="Exclui uma categoria pelo ID",
        operation_description="Exclui uma categoria cadastrada no sistema pelo seu ID.",
        responses={
            200: "Categoria excluída com sucesso",
            404: "Categoria não encontrada"
        },
        tags=["Category"]
    )
    def delete(self, request, pk):
        sucess = CategoryService.delete_by_id_category_view(pk)
        if not sucess:
            return Response({"error": "Categoria não encontrada"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Categoria excluída com sucesso"}, status=status.HTTP_200_OK)