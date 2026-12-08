from django.contrib import admin
from .models import Juguete

@admin.register(Juguete)
class JugueteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'edad_recomendada', 'precio', 'stock')
    search_fields = ('nombre', 'categoria')
    list_filter = ('categoria',)