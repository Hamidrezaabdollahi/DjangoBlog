from django.contrib import admin
from .models import Post


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'text', 'datetime_created', 'datetime_modified', 'status')
    list_filter = ('status', 'datetime_created',)
    search_fields = ('title', 'text')



admin.site.register(Post, PostAdmin)
