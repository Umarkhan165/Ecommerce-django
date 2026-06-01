from django.contrib import admin
from .models import Ecommerce, Cart, CartItem

class EcommerceAdmin(admin.ModelAdmin):
    list_display = ('prod_name', 'owner', 'price', 'created_at')
    list_filter = ('owner', 'created_at')
    search_fields = ('prod_name', 'owner__username')
    readonly_fields = ('created_at', 'updated_at')

admin.site.register(Ecommerce, EcommerceAdmin)
admin.site.register(Cart)
admin.site.register(CartItem)