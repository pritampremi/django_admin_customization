from django.contrib import admin

# Register your models here.

from app.models import *

class WebpageCustomization(admin.ModelAdmin):
    list_display=('name','topic_name','url','email')
    list_editable=('email',)
    list_display_links=('name','topic_name')
    list_filter=('name','topic_name')
    list_per_page=3
    search_fields=('name',)



admin.site.register(Topic)
admin.site.register(Webpage,WebpageCustomization)



admin.site.site_header='DJANGO ADMIN'
admin.site.index_title='SITE ADMIN'
admin.site.site_title='admin'
