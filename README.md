# Django Basic App - Step-by-Step Creation Guide

This guide documents the complete process of creating this Django application from scratch. Follow these steps to build a basic blog application with Django, including models, views, templates, and deployment configuration.

## 1. Project Initialization

### 1.1. Create Project Directory and Virtual Environment

First, create a new directory for your project and set up a Python virtual environment to manage dependencies.

```bash
# Create project directory
mkdir django-basic
cd django-basic

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# Linux/macOS:
source venv/bin/activate
# Windows:
# venv\Scripts\activate
```

### 1.2. Install Dependencies

Install Django and other necessary packages. We use `gunicorn` for the production server and `whitenoise` for serving static files.

```bash
pip install django gunicorn whitenoise
```

Generate a `requirements.txt` file to track these dependencies:

```bash
pip freeze > requirements.txt
```

### 1.3. Start Django Project

Initialize the Django project. note the `.` at the end to create it in the current directory.

```bash
django-admin startproject config .
```

### 1.4. Create Django App

Create a new app named `core` where our blog logic will reside.

```bash
python manage.py startapp core
```

## 2. Configuration

### 2.1. Update `settings.py`

Open `config/settings.py` and make the following changes:

1.  **Register the App**: Add `'core'` to `INSTALLED_APPS`.
2.  **Middleware Service**: Add `'whitenoise.middleware.WhiteNoiseMiddleware'` to `MIDDLEWARE` (place it after `SecurityMiddleware`).
3.  **Static Files**: Configure `STATIC_ROOT`.
4.  **Hosts**: Update `ALLOWED_HOSTS`.

```python
# config/settings.py

ALLOWED_HOSTS = ['*']  # For development/demo purposes

INSTALLED_APPS = [
    # ... existing apps ...
    'core', # Add this
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware', # Add this
    # ... other middleware ...
]

# ...

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles' # Add this
```

### 2.2. Configure URLs

Include the `core` app's URLs in the main project configuration.

```python
# config/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')), # Add this
]
```

## 3. Core Logic Implementation

### 3.1. Define the Model

Create the database model for blog posts in `core/models.py`.

```python
# core/models.py
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
```

### 3.2. Create the Form

Create `core/forms.py` to handle post creation.

```python
# core/forms.py
from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
        }
```

### 3.3. Create Views

Define views to list, view, and create posts in `core/views.py`.

```python
# core/views.py
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

class PostListView(ListView):
    model = Post
    template_name = 'core/post_list.html'
    context_object_name = 'posts'
    ordering = ['-created_at']

class PostDetailView(DetailView):
    model = Post
    template_name = 'core/post_detail.html'

class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'core/post_form.html'
    success_url = reverse_lazy('post-list')
```

### 3.4. Define App URLs

Create `core/urls.py` and map the views.

```python
# core/urls.py
from django.urls import path
from .views import PostListView, PostDetailView, PostCreateView

urlpatterns = [
    path('', PostListView.as_view(), name='post-list'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/new/', PostCreateView.as_view(), name='post-create'),
]
```

### 3.5. Register in Admin

Register the model in `core/admin.py` so it appears in the admin panel.

```python
# core/admin.py
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
```

## 4. Templates

Create the `core/templates/core/` directory and add the following HTML files.

**`base.html`** (Main layout with Bootstrap):
```html
<!DOCTYPE html>
<html>
<head>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <title>Django Basic</title>
</head>
<body>
    <!-- Navbar and Content Block -->
    <div class="container mt-4">
        {% block content %}{% endblock %}
    </div>
</body>
</html>
```

**`post_list.html`**:
```html
{% extends 'core/base.html' %}
{% block content %}
    <h1>Blog Posts</h1>
    {% for post in posts %}
        <div class="card mb-3">
            <div class="card-body">
                <h2><a href="{% url 'post-detail' post.pk %}">{{ post.title }}</a></h2>
                <p>{{ post.content|truncatewords:30 }}</p>
            </div>
        </div>
    {% endfor %}
{% endblock %}
```

*(Create `post_detail.html` and `post_form.html` similarly)*

## 5. Final Setup

### 5.1. Database Migration

Create the database tables based on your models.

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5.2. Create Admin User

Create a superuser to access the admin site.

```bash
python manage.py createsuperuser
```

### 5.3. Run Server

**Development Server:**
Start the Django development server for local testing.

```bash
python manage.py runserver
```

**Production Server (Gunicorn):**
To run the application using Gunicorn (as you would in production):

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

Visit `http://127.0.0.1:8000/` to see your app!
