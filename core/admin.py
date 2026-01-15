from django.contrib import admin
from .models import Chassi, Carro, Montadora

@admin.register(Chassi)
class ChassiAdmin(admin.ModelAdmin):
    list_display = ('numero',)
    search_fields = ('numero',)

@admin.register(Montadora)
class MontadoraAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)

@admin.register(Carro)
class CarroAdmin(admin.ModelAdmin):
    list_display = ('fabricante', 'modelo', 'ano', 'preco', 'chassi', 'get_motoristas')
    search_fields = ('fabricante', 'modelo', 'chassi__numero')
    list_filter = ('ano', 'fabricante')

    def get_motoristas(self, obj):
        return ", ".join([str(motorista) for motorista in obj.motoristas.all()])

    get_motoristas.short_description = 'Motoristas'