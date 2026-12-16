from django.contrib import admin
from .models import Todo
from .models import Category




admin.site.site_title = 'OAuth in Django Demo'
admin.site.site_header = 'OAuth in Django Demo'
admin.site.index_title = 'OAuth in Django Demo'



class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'deletable')


class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'is_completed', 'should_be_completed_by_date', 'created', 'last_updated', 'category')


admin.site.register(Category, CategoryAdmin)
admin.site.register(Todo, TodoAdmin)
