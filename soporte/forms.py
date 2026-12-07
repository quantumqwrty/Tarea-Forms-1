from django import forms
from .models import Ticket

# ==============================================================================
# TODO 1: Crear TicketForm heredando de forms.ModelForm
# - Ligado al modelo Ticket.
# - Declarar `fields` explícitamente con los 4 campos editables.
# - PROHIBIDO usar fields = "__all__" o exclude.
# ==============================================================================


# ==============================================================================
# TODO 2: Crear FiltroTicketForm heredando de forms.Form
# - Campo `buscar`: CharField opcional (required=False).
# - Campo `prioridad`: ChoiceField opcional (required=False) que incluya
#   la opción ("", "Todas") + las prioridades definidas en Ticket.
# ==============================================================================
