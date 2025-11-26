from django.contrib import admin
from .models import Guest, DressCodeImage

@admin.register(Guest)
class GuestAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'attendance', 'drinks', 'other_drink', 'created_at']
    list_filter = ['attendance', 'created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['created_at']

@admin.register(DressCodeImage)
class DressCodeImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'order']
    list_editable = ['order']