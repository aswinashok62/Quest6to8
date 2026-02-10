from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('create/', views.create_blog, name='create_blog'),
    path('edit/<int:blog_id>/', views.edit_blog, name='edit_blog'),
    path('delete/<int:blog_id>/', views.delete_blog, name='delete_blog'),
    
    
    # Custom Admin URLs
    path('custom-admin/login/', views.admin_login, name='admin_login'),
    path('custom-admin/logout/', views.admin_logout, name='admin_logout'),
    path('custom-admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    # User management for admin
    path('custom-admin/edit_blog/<int:blog_id>/', views.admin_edit_blog, name='admin_edit_blog'),
    path('custom-admin/block_user/<int:user_id>/', views.block_user, name='block_user'),
    path('custom-admin/unblock_user/<int:user_id>/', views.unblock_user, name='unblock_user'),
    path('custom-admin/delete_user/<int:user_id>/', views.delete_user, name='delete_user'),



    path('add-comment/', views.add_comment, name='add_comment'),
    path('blog/<int:blog_id>/', views.blog_detail, name='blog_detail'),




]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



# This line tells Django to serve uploaded media files during development 
# (when DEBUG = True in settings.py).

# When we upload images or files (like profile pictures, blog images),
# They are stored in the MEDIA_ROOT folder.
# Django must show (serve) these files when accessed via the browser.
# This automatic serving happens only when the project is in development mode.