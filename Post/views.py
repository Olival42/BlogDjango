from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .serializers import PostSerializer
from .services import PostService
from rest_framework.parsers import MultiPartParser, FormParser

# Create your views here.
class RegisterPostView(APIView):
    parser_classes = [MultiPartParser, FormParser]
    
    @swagger_auto_schema(
        operation_summary="Registrar um novo post",
        operation_description="Cria um novo post no banco de dados",
        manual_parameters=[
            openapi.Parameter(
                "title", openapi.IN_FORM, description="Título do post",
                type=openapi.TYPE_STRING, required=True
            ),
            openapi.Parameter(
                "content", openapi.IN_FORM, description="Conteúdo do post",
                type=openapi.TYPE_STRING, required=True
            ),
            openapi.Parameter(
                "image", openapi.IN_FORM, description="Imagem do post",
                type=openapi.TYPE_FILE, required=False
            ),
            openapi.Parameter(
                "category_id", openapi.IN_FORM, description="ID da categoria",
                type=openapi.TYPE_INTEGER, required=True
            ),
        ],
        responses={
            201: PostSerializer,
            400: "Erro de validação"
        },
        tags=["Post"]
    )
    def post(self, request):
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            post = PostService.create_post(serializer.validated_data)
            serializer_response = PostSerializer(post)
            return Response(serializer_response.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class FindAllPostView(APIView):
    @swagger_auto_schema(
        operation_summary="Listar todos os posts",
        operation_description="Retorna todas os posts cadastradas no sistema.",
        responses={200: PostSerializer(many=True)},
        tags=["Post"]
    )
    def get(self, request):
        categories = PostService.find_all_post()
        serializer = PostSerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class FindByIdPostView(APIView):
    @swagger_auto_schema(
        operation_summary="Lista um post pelo ID",
        operation_description="Retorna um post cadastrado no sistema pelo seu ID.",
        responses={
            200: PostSerializer,
            404: "Post não encontrado"
        },
        tags=["Post"]
    )
    def get(self, request, pk):
        post = PostService.find_by_id_post(pk)
        if not post:
            return Response({"error": "Post não encontrado"}, status=status.HTTP_404_NOT_FOUND)
        serializer = PostSerializer(post)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class DeleteByIdPostView(APIView):
    @swagger_auto_schema(
        operation_summary="Exclui um post pelo ID",
        operation_description="Exclui um post cadastrado no sistema pelo seu ID.",
        responses={
            200: "Post excluido com sucesso",
            404: "Categoria não encontrada"
        },
        tags=["Post"]
    )
    def delete(self, request, pk):
        sucess = PostService.delete_by_id(pk)
        if not sucess:
            return Response({"error": "Post não encontrada"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Post excluido com sucesso"}, status=status.HTTP_200_OK)
    
class UpdatePostView(APIView):
    parser_classes = [MultiPartParser, FormParser]
    
    @swagger_auto_schema(
        operation_summary="Atualiza um post existente",
        operation_description="Atualiza um post no banco de dados pelo ID",
        manual_parameters=[
            openapi.Parameter("title", openapi.IN_FORM, description="Título do post", type=openapi.TYPE_STRING, required=False),
            openapi.Parameter("content", openapi.IN_FORM, description="Conteúdo do post", type=openapi.TYPE_STRING, required=False),
            openapi.Parameter("image", openapi.IN_FORM, description="Imagem do post", type=openapi.TYPE_FILE, required=False),
            openapi.Parameter("category_id", openapi.IN_FORM, description="ID da categoria", type=openapi.TYPE_INTEGER, required=False),
        ],
        responses={
            200: PostSerializer,
            400: "Erro de validação",
            404: "Post não encontrado"
        },
        tags=["Post"]
    )
    def patch(self, request, pk):
        post = PostService.find_by_id_post(pk)
        if not post:
            return Response({"error": "Post não encontrado"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = PostSerializer(instance=post, data=request.data, partial=True, is_update=True)
        if serializer.is_valid(raise_exception=True):
            post = PostService.update_by_id(pk, serializer.validated_data)
            serializer_response = PostSerializer(post)
            return Response(serializer_response.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
