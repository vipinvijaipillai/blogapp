from django.contrib import admin
from .models import Category
from .models import Blog
# Register your models here.


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'updated_at']
    list_display_links = ['name']


class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'author', 'status','is_featured']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('id','title', 'category__name','status')
    list_editable = ('is_featured',)
admin.site.register(Category, CategoryAdmin)

admin.site.register(Blog,BlogAdmin)
