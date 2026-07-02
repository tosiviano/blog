from django.shortcuts import render
from . models import Post, Category, Comment
from . forms import CommentForm 

# Create your views here.
def home(request):
    posts = Post.objects.all().order_by('-created')
    context = {
        'posts': posts
    }
    return render(request, 'blog/home.html', context)


def category(request, category):
    posts = Post.objects.filter(categories_name_contain='category').order_by('-created')
    context = {
            'posts':posts,
            'category':category
    }
             
    return render(request, 'blog/category.html', context)


def blog_detail(request, pk):
    post = Post.objects.get(pk=pk)
    comments= Comment.objects.filter(post=post)
    context = {
        'post':post,
         'comments':comments,
         'form':CommentForm()
    }
                
    return render(request, 'blog/detail.html', context)