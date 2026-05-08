from django.http import HttpResponseNotFound , Http404
from django.shortcuts import render , get_object_or_404
from .models import Post
from .forms import TechersForm

# Create your views here.

def home(request):
    all_post = Post.objects.all()
    print(all_post)

    return render(request, 'posts/index.html' , {'posts' : all_post})

def index(request):
    all_post = Post.objects.all()
    print(all_post)
    return render(request, 'posts/index.html', {'posts' : all_post})

def post(request, id):
    post = get_object_or_404(Post, id = id)
    return render(request, 'posts/post.html' , {'post_dict' : post})

def teacher(request):
    if request.method == "POST":
        print("POST REQUEST")
    
    form = TechersForm()
    return render(request, 'posts/teachers.html' ,{'form': form})


