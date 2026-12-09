from django.contrib import admin

import blog.models as models
class BaseAdmin(admin.ModelAdmin):
    list_display = ('added_at','updated_at')

import blog.models as models
@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'id', 'order_num')
    list_display_links = ('name', 'id')
    search_fields = ('name',)
    list_editable = ('order_num',)

@admin.register(models.News)
class NewsAdmin(admin.ModelAdmin):
    search_fields = ("title",)
    list_editable = ("status",)
    list_display_links = ("id", "title")
    list_filter = ("added_at", "published_at", "status")
    list_display = ('id', 'title', 'category', 'view_count', 'status',  "added_at", "published_at")

@admin.register(models.Comment)
class CommentAdmin(admin.ModelAdmin):
    ...