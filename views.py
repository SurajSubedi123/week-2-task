from django.shortcuts import render

# Create your views here.
from django.views.generic import ListView
from .models import Post

class BlogListView(ListView):
    model = Post
    templete_name = "blog/home.html"

