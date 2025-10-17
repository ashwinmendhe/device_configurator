from django.contrib import admin
from .models import software_version
# Register your models here.

# --- Your custom admin site name ---
admin.site.site_header = "Tag Version Manangement"       # Top header
admin.site.site_title = "Mozark Operations"        # Title of browser tab
admin.site.index_title = "Tag Version Manangement"   # Index page title

@admin.register(software_version)
class softwareAdmin(admin.ModelAdmin):
    list_display =  ['id', 'tenant_name', 'location', 'controller', 'controller_id', 'last_CE', 'last_binary', 'last_CE_timestamp', 'current_CE', 'current_binary', 'current_CE_timestamp', 'last_FE', 'last_FE_timestamp', 'current_FE', 'current_FE_timestamp', 'last_BE', 'last_BE_timestamp', 'current_BE', 'current_BE_timestamp', 'additional_field1', 'additional_field2', 'additional_field3']
