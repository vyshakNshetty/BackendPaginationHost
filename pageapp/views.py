from django.shortcuts import render

# Create your views here.
from .serializers import *
from .models import *
from rest_framework.viewsets import ModelViewSet
from rest_framework.pagination import PageNumberPagination

class ReviewPagination(PageNumberPagination):
    page_size = 4
    page_size_query_param = 'page_size'
    max_page_size = 5

class ReviewViewSet(ModelViewSet):
    queryset = Review.objects.all().order_by('-id')
    serializer_class = ReviewSerializer
    pagination_class = ReviewPagination
    