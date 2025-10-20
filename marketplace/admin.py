from django.contrib import admin
from .models import Textbook

@admin.register(Textbook)
class TextbookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'course_code', 'condition', 'availability', 'owner', 'created_at')
    list_filter = ('course_code', 'condition', 'availability', 'owner')
    search_fields = ('title', 'author', 'course_code', 'owner__username')
    readonly_fields = ('created_at',)
from .models import Textbook, Need

@admin.register(Need)
class NeedAdmin(admin.ModelAdmin):
    list_display = ('owner', 'course_code', 'preferred_condition', 'created_at')
    list_filter = ('course_code', 'preferred_condition')
    search_fields = ('owner__username', 'course_code')
