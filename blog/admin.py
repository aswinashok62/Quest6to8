from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Blog,Comment

class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'author__username')
    list_filter = ('author', 'created_at')

admin.site.register(Blog, BlogAdmin)

admin.site.register(Comment)
