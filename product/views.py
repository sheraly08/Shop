from rest_framework import generics
from .models import Category, Product, Review
from .serializers import (CategorySerializer, CategoryDetailSerializer,
                          ProductSerializer, ProductDetailSerializer, ReviewSerializer,
                          ReviewDetailSerializer, ProductReviewSerializer, CategoryValidateSerializer,
                          ProductValidateSerializer, ReviewValidateSerializer)


# ===================== CBV (generics) =====================

# ---------- Category ----------
class CategoryListCreateAPIView(generics.ListCreateAPIView):
    queryset = Category.objects.prefetch_related('products').all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CategoryValidateSerializer
        return CategorySerializer


class CategoryDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return CategoryValidateSerializer
        return CategoryDetailSerializer


# ---------- Product ----------
class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ProductValidateSerializer
        return ProductSerializer


class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return ProductValidateSerializer
        return ProductDetailSerializer


# ---------- Review ----------
class ReviewListCreateAPIView(generics.ListCreateAPIView):
    queryset = Review.objects.select_related('product').all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ReviewValidateSerializer
        return ReviewSerializer


class ReviewDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    lookup_field = 'id'

    def get_serializer_class(self):
        if self.request.method in ('PUT', 'PATCH'):
            return ReviewValidateSerializer
        return ReviewDetailSerializer


# ---------- Product + reviews ----------
class ProductReviewListAPIView(generics.ListAPIView):
    queryset = Product.objects.prefetch_related('reviews').all()
    serializer_class = ProductReviewSerializer



# ===================== FBV (старая версия) =====================

# from rest_framework.response import Response
# from .models import Category, Product, Review
# from .serializers import (CategorySerializer, CategoryDetailSerializer,
#                           ProductSerializer, ProductDetailSerializer, ReviewSerializer,
#                           ReviewDetailSerializer, ProductReviewSerializer, CategoryValidateSerializer,
#                           ProductValidateSerializer, ReviewValidateSerializer)
# from rest_framework import status
# from rest_framework.decorators import  api_view
#
# # Create your views here.
# @api_view(http_method_names=['GET', 'POST'])
# def category_list_api_view(request):
#     if request.method == "GET":
#         categories = Category.objects.prefetch_related('products').all()
#         list_ = CategorySerializer(categories, many=True).data
#         return Response(data=list_)
#
#     else:
#         serializer = CategoryValidateSerializer(data=request.data)
#         if not serializer.is_valid():
#             return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)
#
#         name = serializer.validated_data.get("name")
#
#         category = Category.objects.create(name=name)
#
#
#         return Response(status=status.HTTP_201_CREATED, data=CategoryDetailSerializer(category).data)
#
#
#
# @api_view(http_method_names=['GET', 'PUT', 'DELETE'])
# def category_detail_api_view(request, id):
#     try:
#         category = Category.objects.get(id=id)
#     except Category.DoesNotExist:
#         return Response(status = status.HTTP_404_NOT_FOUND)
#     if request.method == "GET":
#         data = CategoryDetailSerializer(category, many=False).data
#         return Response(data=data)
#     elif request.method == "DELETE":
#         category.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
#     else:
#         serializer = CategoryValidateSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#
#         category.name = serializer.validated_data.get("name")
#
#         category.save()
#         return Response(status=status.HTTP_200_OK, data=CategoryDetailSerializer(category).data)
#
#
#
# @api_view(http_method_names=['GET', 'POST'])
# def product_list_api_view(request):
#     if request.method == "GET":
#         products = Product.objects.all()
#         list_ = ProductSerializer(products, many=True).data
#
#         return Response(data=list_)
#
#     # POST
#
#     serializer = ProductValidateSerializer(data=request.data)
#     if not serializer.is_valid():
#         return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)
#
#     title = serializer.validated_data.get("title")
#     description = serializer.validated_data.get("description")
#     price = serializer.validated_data.get("price")
#     category = serializer.validated_data.get("category")
#
#     product = Product.objects.create(title=title, description=description, price=price, category=category)
#
#     return Response(data=ProductDetailSerializer(product).data, status=status.HTTP_201_CREATED)
#
#
# @api_view(http_method_names=['GET', 'PUT', 'DELETE'])
# def product_detail_api_view(request, id):
#     try:
#         product = Product.objects.get(id=id)
#     except Product.DoesNotExist:
#         return Response(status = status.HTTP_404_NOT_FOUND)
#     if request.method == "GET":
#
#         data = ProductDetailSerializer(product, many=False).data
#         return Response(data=data)
#
#     elif request.method == "DELETE":
#         product.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
#
#     else:
#         serializer = ProductValidateSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#
#         product.title = serializer.validated_data.get("title")
#         product.description = serializer.validated_data.get("description")
#         product.price = serializer.validated_data.get("price")
#         product.category = serializer.validated_data.get("category")
#
#         product.save()
#
#         return  Response(data=ProductDetailSerializer(product).data, status=status.HTTP_200_OK)
#
#
#
#
#
#
# @api_view(http_method_names=['GET', 'POST'])
# def review_list_api_view(request):
#     if request.method == 'GET':
#         reviews = Review.objects.select_related('product').all()
#         list_ = ReviewSerializer(reviews, many=True).data
#
#         return Response(data=list_)
#
#     serializer = ReviewValidateSerializer(data=request.data)
#     if not serializer.is_valid():
#         return Response(status=status.HTTP_400_BAD_REQUEST, data=serializer.errors)
#
#     text = serializer.validated_data["text"]
#     stars = serializer.validated_data['stars']
#     product = serializer.validated_data['product']
#
#     review = Review.objects.create(text=text, stars=stars, product=product)
#     return Response(data=ReviewDetailSerializer(review).data, status=status.HTTP_201_CREATED)
#
# @api_view(http_method_names=['GET', 'PUT', 'DELETE'])
# def review_detail_api_view(request, id):
#     try:
#         review = Review.objects.get(id=id)
#     except Review.DoesNotExist:
#         return Response(status = status.HTTP_404_NOT_FOUND)
#     if request.method == 'GET':
#
#         data = ReviewDetailSerializer(review, many=False).data
#         return Response(data=data)
#     elif request.method == 'DELETE':
#         review.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
#
#     else:
#         serializer = ReviewValidateSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#
#         review.text = serializer.validated_data['text']
#         review.stars = serializer.validated_data['stars']
#         review.product = serializer.validated_data['product']
#         review.save()
#
#         return Response(data=ReviewDetailSerializer(review).data)
#
# @api_view(http_method_names=['GET'])
# def product_review_api_view(request):
#     products = Product.objects.prefetch_related('reviews').all()
#     list_ = ProductReviewSerializer(products, many=True).data
#
#     return Response(data=list_)
