from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

class PostListView(ListView):
    """
    View to display a list of all blog posts.
    Ordered by creation date (newest first).
    """
    model = Post
    template_name = 'core/post_list.html'
    context_object_name = 'posts'
    ordering = ['-created_at']

class PostDetailView(DetailView):
    """
    View to display the details of a single blog post.
    """
    model = Post
    template_name = 'core/post_detail.html'

class PostCreateView(CreateView):
    """
    View to create a new blog post.
    Redirects to the post list upon success.
    """
    model = Post
    form_class = PostForm
    template_name = 'core/post_form.html'
    success_url = reverse_lazy('post-list')
