from django.contrib import admin
from .models import Product, Order, OrderItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'available', 'created_at')
    list_filter = ('available',)
    search_fields = ('name',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'customer_name',
        'phone',
        'total_price',
        'status',
        'created_at',
    )
    list_filter = ('status', 'created_at')
    search_fields = ('customer_name', 'phone')
    list_editable = ('status',)
    readonly_fields = ('created_at',)
    inlines = [OrderItemInline]
