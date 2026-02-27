from django.contrib import admin
from .models import Scholarship, Application


@admin.register(Scholarship)
class ScholarshipAdmin(admin.ModelAdmin):
    list_display = ('title', 'amount', 'deadline')
    search_fields = ('title',)
    list_filter = ('deadline',)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('student', 'scholarship', 'status', 'applied_on')
    list_filter = ('status',)
    list_editable = ('status',)   # ✅ THIS LINE ADDED