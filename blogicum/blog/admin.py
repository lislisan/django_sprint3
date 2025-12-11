# Register your models here.
from django.contrib import admin
from .models import Category, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'slug',
        'is_published',
        'created_at'
    )
    list_editable = ('is_published',)
    list_filter = ('is_published',)
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}

    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'slug')
        }),
        ('Публикация', {
            'fields': ('is_published', 'created_at'),
            'classes': ('collapse',)
        }),
    )

    readonly_fields = ('created_at',)


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'is_published',
        'created_at'
    )
    list_editable = ('is_published',)
    list_filter = ('is_published',)
    search_fields = ('name',)

    fieldsets = (
        (None, {
            'fields': ('name',)
        }),
        ('Публикация', {
            'fields': ('is_published', 'created_at'),
            'classes': ('collapse',)
        }),
    )

    readonly_fields = ('created_at',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'author',
        'pub_date',
        'category',
        'location',
        'is_published',
        'created_at'
    )
    list_editable = ('is_published', 'category', 'location')
    list_filter = ('is_published', 'category', 'location', 'pub_date')
    search_fields = ('title', 'text')
    date_hierarchy = 'pub_date'

    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'text', 'author')
        }),
        ('Категория и местоположение', {
            'fields': ('category', 'location')
        }),
        ('Публикация', {
            'fields': ('pub_date', 'is_published', 'created_at'),
            'classes': ('collapse',)
        }),
    )

    readonly_fields = ('created_at',)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "author":
            kwargs["initial"] = request.user.id
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
