from django.urls import path
from . import views

app_name = "soporte"

urlpatterns = [
    path("", views.lista_tickets, name="lista_tickets"),
    path("nuevo/", views.crear_ticket, name="crear_ticket"),
    path("<int:ticket_id>/editar/", views.editar_ticket, name="editar_ticket"),
    path("<int:ticket_id>/eliminar/", views.eliminar_ticket, name="eliminar_ticket"),
    # RETO EXTRA (CBV): descomenta esta línea cuando implementes EditarTicketCBV
    # path("<int:ticket_id>/editar-cbv/", views.EditarTicketCBV.as_view(), name="editar_ticket_cbv"),
]
