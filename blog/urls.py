from django.urls import path, include

from . import views

urlpatterns = [
    path("blogs/", views.blogs_list_view, name="posts_list"),
    path("<int:pk>/", views.blog_detail_view, name="post_detail")
]
