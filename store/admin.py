from django.contrib import admin

from .models import Category, ContactMessage, NewsletterSubscriber, Product, TagDiscount


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'active']
    list_filter = ['category', 'active']
    search_fields = ['name', 'description']


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ['email', 'created_at']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']


# Register your models here.


@admin.register(TagDiscount)
class TagDiscountAdmin(admin.ModelAdmin):
    list_display = ['tag', 'percentage']
    search_fields = ['tag']
