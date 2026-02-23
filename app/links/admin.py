from django.contrib import admin
from .models import URL

@admin.register(URL)
class URLAdmin(admin.ModelAdmin):
    list_display = ['long_url', 'short_code', 'created_at', 'clicks_count']
