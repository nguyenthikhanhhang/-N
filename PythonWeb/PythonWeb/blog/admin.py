from django.contrib import admin
from blog.models import Post
# Register your models here.
class PostAdmin(admin.ModelAdmin):
    list_display = ["title","date"]
    list_filter = ["date"]
admin.site.register(Post,PostAdmin)