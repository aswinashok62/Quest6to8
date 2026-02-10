from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RegisterForm

from .models import Blog
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully!")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        user = authenticate(request,
                            username=request.POST['username'],
                            password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid Credentials")
    return render(request, 'login.html')



def logout_view(request):
    logout(request)
    return redirect('login')




@login_required
def create_blog(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        image = request.FILES.get('image')
        Blog.objects.create(title=title, content=content, image=image, author=request.user)
        return redirect('home')
    return render(request, 'create_blog.html')


def home(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'blogs': blogs})

@login_required
def edit_blog(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    if blog.author != request.user:
        return redirect('home')
    if request.method == "POST":
        blog.title = request.POST['title']
        blog.content = request.POST['content']
        if request.FILES.get('image'):
            blog.image = request.FILES.get('image')
        blog.save()
        return redirect('home')
    return render(request, 'edit_blog.html', {'blog': blog})

@login_required
def delete_blog(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    if blog.author == request.user:
        blog.delete()
    return redirect('home')




# ---------------- CUSTOM ADMIN START -------------------

from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test

# Check if user is admin/staff
def is_admin(user):
    return user.is_staff

# Admin Login
def admin_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username, password=password)

        if user and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            return render(request, "admin/admin_login.html", {"error": "Invalid admin credentials"})

    return render(request, "admin/admin_login.html")



# Admin Logout
def admin_logout(request):
    logout(request)
    return redirect('admin_login')



# Admin Dashboard
@user_passes_test(is_admin)
def admin_dashboard(request):
    blogs = Blog.objects.all()
    users = User.objects.filter(is_staff=False)
    return render(request, "admin/admin_dashboard.html", {"blogs": blogs, "users": users})

# ---------------- CUSTOM ADMIN END ---------------------





# ---------------- USER MANAGEMENT -------------------

from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test


# Admin edit any blog
@user_passes_test(is_admin)
def admin_edit_blog(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    if request.method == "POST":
        blog.title = request.POST['title']
        blog.content = request.POST['content']
        if request.FILES.get('image'):
            blog.image = request.FILES.get('image')
        blog.save()
        return redirect('admin_dashboard')
    return render(request, "admin/admin_edit_blog.html", {"blog": blog})



# Block a user (set is_active=False)
@user_passes_test(is_admin)
def block_user(request, user_id):
    user = User.objects.get(id=user_id)
    if not user.is_staff:  # Prevent blocking admin
        user.is_active = False
        user.save()
    return redirect('admin_dashboard')

# Unblock a user (set is_active=True)
@user_passes_test(is_admin)
def unblock_user(request, user_id):
    user = User.objects.get(id=user_id)
    if not user.is_staff:
        user.is_active = True
        user.save()
    return redirect('admin_dashboard')

# Delete a user
@user_passes_test(is_admin)
def delete_user(request, user_id):
    user = User.objects.get(id=user_id)
    if not user.is_staff:
        user.delete()
    return redirect('admin_dashboard')







from django.http import JsonResponse
from .models import Comment

@login_required
def add_comment(request):
    if request.method == "POST":
        blog_id = request.POST.get("blog_id")
        text = request.POST.get("text")
        parent_id = request.POST.get("parent_id")

        blog = Blog.objects.get(id=blog_id)

        parent = Comment.objects.get(id=parent_id) if parent_id else None

        comment = Comment.objects.create(
            blog=blog,
            user=request.user,
            text=text,
            parent=parent
        )

        return JsonResponse({
            "status": "ok",
            "comment_id": comment.id,
            "username": request.user.username,
            "text": comment.text,
            "parent_id": parent_id
        })





def blog_detail(request, blog_id):
    blog = Blog.objects.get(id=blog_id)

    # Top-level comments (no parent)
    comments = Comment.objects.filter(blog=blog, parent=None)

    return render(request, "blog_detail.html", {
        "blog": blog,
        "comments": comments
    })

