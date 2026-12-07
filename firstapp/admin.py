from django.contrib import admin

# Register your models here.
from firstapp.models import relation
class relation_admin(admin.ModelAdmin):
    list_display=['name','age','work','relation']
admin.site.register(relation,relation_admin)
