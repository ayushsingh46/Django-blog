from django.urls import path
from posts import views

urlpatterns = [
    path('index/', views.index, name='post-index'),
    path('index/post/<int:id>/',views.post, name='post'),
    path('index/<int:id>/',views.post),
    path('home/', views.home , name='home'),
    path('teachers/', views.teacher, name= "teacher"),
]
