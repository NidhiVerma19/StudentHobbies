from django.contrib import admin

from myapp.models import modelView

# Register your models here.
class modelViewAdmin(admin.ModelAdmin):
    list_display=['id','name','age','hobbies']
    
admin.site.register(modelView,modelViewAdmin)    
    
