from django.shortcuts import get_object_or_404, render
from rest_framework import views, status
from rest_framework.response import Response
from .serializers import products_samples_restSerializer
from rest_framework import viewsets, generics
from .pagination import ProductPagination, ProductLOPagination, ProductCursorPagination
from .models import products_samples_rest
# Create your views here.


# class TestAPIView(views.APIView):
#     serializer_class = testSerializer
#     def get(self,request):
#         content = {
#             "mensaje": "hola",
#             "apiview_info": [
#                 "Usa metodos HTTP como funciones (get, post, patch, put, delete)",
#                 "Es similar a una vista tradicional de Django",
#                 "Nos da el mayor control sobre la logica de nuestra aplicacion",
#             ]
#         }
#         return Response(content)

#     def post(self, request):
#         serializer = self.serializer_class(data=request.data)
#         if serializer.is_valid():
#             name = serializer.validated_data.get("name")
#             mensaje = f"Hola {name}"
#             return Response({"mensaje": mensaje})
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def put(self, request, pk=None):
#         return Response({"mensaje": "Se ha llamado al metodo PUT"})
#     def patch(self, request, pk=None):
#         return Response({"mensaje": "Se ha llamado al metodo PATCH"})
#     def delete(self, request, pk=None):
#         return Response({"mensaje": "Se ha llamado al metodo DELETE"})



class TestViewSet(viewsets.ViewSet):
    serializer_class = products_samples_restSerializer
    """Regresa un listado de caracteristicas de los viewsets"""
    def list(self, request):
        queryset = products_samples_rest.objects.all()
        serializer = self.serializer_class(queryset, many=True)

        return Response(serializer.data)

    def create(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, pk=None):
        queryset = get_object_or_404(products_samples_rest, pk=pk)
        serializer = self.serializer_class(queryset, many=False)
        return Response(serializer.data)
    def update(self, request, pk=None):
        queryset = get_object_or_404(products_samples_rest, pk=pk)
        serializer = self.serializer_class(queryset, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def partial_update(self, request, pk=None):
        queryset = get_object_or_404(products_samples_rest, pk=pk)
        serializer = self.serializer_class(queryset, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def destroy(self, request, pk=None):
        queryset = get_object_or_404(products_samples_rest, pk=pk)
        queryset.delete()
        return Response({"mensaje": "Registro eliminado correctamente"})


class TestViewSet(generics.ListAPIView):
    queryset = products_samples_rest.objects.all()
    pagination_class = ProductCursorPagination
    serializer_class = products_samples_restSerializer