from rest_framework.response import Response
from .models import Category, Product, Review
from .serializers import CategorySerializer, CategoryDetailSerializer, ProductSerializer, ProductDetailSerializer, ReviewSerializer, ReviewDetailSerializer, ProductReviewSerializer
from rest_framework import status
from rest_framework.decorators import  api_view

# Create your views here.
@api_view(http_method_names=['GET', 'POST'])
def category_list_api_view(request):
    if request.method == "GET":
        categories = Category.objects.prefetch_related('products').all()
        list_ = CategorySerializer(categories, many=True).data
        return Response(data=list_)

    else:
        name = request.data.get("name")

        category = Category.objects.create(name=name)

        return Response(status=status.HTTP_201_CREATED, data=CategoryDetailSerializer(category).data)



@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def category_detail_api_view(request, id):
    try:
        category = Category.objects.get(id=id)
    except Category.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    if request.method == "GET":
        data = CategoryDetailSerializer(category, many=False).data
        return Response(data=data)
    elif request.method == "DELETE":
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    else:
        category.name = request.data.get('name')
        category.save()
        return Response(status=status.HTTP_200_OK, data=CategoryDetailSerializer(category).data)



@api_view(http_method_names=['GET', 'POST'])
def product_list_api_view(request):
    if request.method == "GET":
        products = Product.objects.all()
        list_ = ProductSerializer(products, many=True).data

        return Response(data=list_)

    # POST
    title = request.data.get('title')
    description = request.data.get('description')
    price = request.data.get('price')
    category_id = request.data.get('category_id')

    product = Product.objects.create(title=title, description=description, price=price, category_id=category_id)

    return Response(data=ProductDetailSerializer(product).data, status=status.HTTP_201_CREATED)


@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def product_detail_api_view(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    if request.method == "GET":

        data = ProductDetailSerializer(product, many=False).data
        return Response(data=data)

    elif request.method == "DELETE":
        product.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    else:
        product.title = request.data.get('title')
        product.description = request.data.get('description')
        product.price = request.data.get('price')
        product.category_id = request.data.get('category_id')
        product.save()
        return  Response(data=ProductDetailSerializer(product).data, status=status.HTTP_200_OK)






@api_view(http_method_names=['GET', 'POST'])
def review_list_api_view(request):
    if request.method == 'GET':
        reviews = Review.objects.select_related('product').all()
        list_ = ReviewSerializer(reviews, many=True).data

        return Response(data=list_)

    text = request.data.get('text')
    stars = request.data.get('stars')
    product_id = request.data.get('product_id')

    review = Review.objects.create(text=text, stars=stars, product_id=product_id)
    return Response(data=ReviewDetailSerializer(review).data, status=status.HTTP_201_CREATED)

@api_view(http_method_names=['GET', 'PUT', 'DELETE'])
def review_detail_api_view(request, id):
    try:
        review = Review.objects.get(id=id)
    except Review.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    if request.method == 'GET':

        data = ReviewDetailSerializer(review, many=False).data
        return Response(data=data)
    elif request.method == 'DELETE':
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    else:
        review.text = request.data.get('text')
        review.stars = request.data.get('stars')
        review.product_id = request.data.get('product_id')
        review.save()
        return Response(data=ReviewDetailSerializer(review).data)

@api_view(http_method_names=['GET'])
def product_review_api_view(request):
    products = Product.objects.prefetch_related('reviews').all()
    list_ = ProductReviewSerializer(products, many=True).data

    return Response(data=list_)

