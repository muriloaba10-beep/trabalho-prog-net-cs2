from django.contrib import admin

from .models import Time

@admin.register(Time)
class TimeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'ano', 'conquista', 'favorito')
    search_fields = ('nome', 'jogadores')
