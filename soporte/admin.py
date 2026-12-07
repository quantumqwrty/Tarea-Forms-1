from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "correo_solicitante", "prioridad", "creado_en")
    list_filter = ("prioridad",)
    search_fields = ("titulo", "correo_solicitante")
