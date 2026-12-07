from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .models import Ticket
# TODO: importar TicketForm y FiltroTicketForm desde .forms


def lista_tickets(request):
    """
    TODO:
    1. Instanciar FiltroTicketForm con request.GET.
    2. Obtener Ticket.objects.all().
    3. Si el formulario es válido, leer `buscar` y `prioridad` desde
       form_filtro.cleaned_data (NO usar request.GET.get() a mano) y filtrar.
    4. Pasar `tickets` y `form_filtro` al contexto del template.
    """
    tickets = Ticket.objects.all()
    return render(request, "soporte/lista_tickets.html", {
        "tickets": tickets,
        "form_filtro": None,
    })


def crear_ticket(request):
    """
    TODO:
    1. Si request.method == "POST":
       - Instanciar TicketForm(request.POST).
       - Si es válido: guardar con form.save(), agregar messages.success(...)
         y redirigir a "soporte:lista_tickets" (patrón PRG).
       - Si NO es válido: caer al render() conservando el form con sus errores.
    2. Si es GET: instanciar TicketForm() vacío.
    """
    return render(request, "soporte/ticket_form.html", {
        "form": None,
        "accion": "Crear",
    })


def editar_ticket(request, ticket_id):
    """
    TODO:
    1. Obtener el ticket por ID usando get_object_or_404 (debe devolver 404 si no existe).
    2. En POST: validar TicketForm(request.POST, instance=ticket), guardar y redirigir.
    3. En GET: instanciar TicketForm(instance=ticket) precargado.
    """
    return HttpResponse("TODO: Implementar editar_ticket")


def eliminar_ticket(request, ticket_id):
    """
    TODO:
    1. Obtener el ticket con get_object_or_404.
    2. En GET: solo renderizar "soporte/confirmar_eliminar.html" mostrando el ticket.
       PROHIBIDO borrar en GET.
    3. En POST: ejecutar ticket.delete(), agregar messages.success(...) y redirigir.
    """
    return HttpResponse("TODO: Implementar eliminar_ticket")


# ==============================================================================
# RETO EXTRA (OPCIONAL):
# Implementa EditarTicketCBV heredando de django.views.generic.UpdateView
# reutilizando exactamente el mismo TicketForm y "soporte/ticket_form.html".
# ==============================================================================
