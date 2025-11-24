from django.contrib import admin
from .models import EntryPoint, Child
from .services.entry_point import EntryPointService

@admin.register(EntryPoint)
class EntryPointAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'get_childs_count']
    search_fields = ['name']
    
    def get_childs_count(self, obj):
        # Находим путь к этому элементу (упрощённо)
        return Child.objects.filter(parent=obj).count()
    get_childs_count.short_description = 'Child Count'
    
    actions = ['rebuild_tree']
    
    def rebuild_tree(self, request, queryset):
        # Кастомное действие для админки
        pass

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ['parent', 'child']
    list_filter = ['parent']