# Tarea-Forms-1
Práctica 1 — CRUD de Tickets de Soporte (Form + ModelForm + HTTP)

Objetivo: Construir un CRUD completo usando vistas basadas en función (FBV) donde convivan un forms.Form y un forms.ModelForm dentro de la misma aplicación, aplicando correctamente los métodos HTTP (GET y POST), protección CSRF y el patrón PRG (Post/Redirect/Get).

Qué vas a construir
Una app soporte para gestionar tickets de soporte técnico con 4 operaciones:

Leer y filtrar (GET): listado de tickets con un buscador que usa forms.Form.

Crear (GET + POST): alta de un ticket nuevo usando forms.ModelForm.

Editar (GET + POST): edición de un ticket existente reutilizando el mismo ModelForm con instance.

Eliminar (GET confirmación + POST borrado): pantalla de confirmación que nombra el ticket antes de borrarlo.

Pasos a seguir
Modelo (soporte/models.py)

Crea el modelo Ticket con estos campos:

titulo: CharField(max_length=120)

descripcion: TextField()

correo_solicitante: EmailField()

prioridad: CharField(max_length=10, choices=...) con opciones baja, media, alta (default 'media').

creado_en: DateTimeField(auto_now_add=True)

Genera y aplica las migraciones (makemigrations y migrate).

Formularios (soporte/forms.py)

TicketForm(forms.ModelForm): ligado al modelo Ticket. Declara fields de forma explícita con los 4 campos editables (prohibido usar fields = "__all__" o exclude).

FiltroTicketForm(forms.Form): formulario independiente de la BD con dos campos opcionales (required=False):

buscar: CharField para buscar texto en título o correo.

prioridad: ChoiceField que incluya una opción vacía (("", "Todas")) más las prioridades de Ticket.

Vistas 100% FBV (soporte/views.py) y rutas (soporte/urls.py)

lista_tickets(request): instancia FiltroTicketForm(request.GET). Si el formulario es válido, lee los filtros desde form.cleaned_data y filtra los tickets (ordenados del más reciente al más antiguo). No leas request.GET.get(...) directamente.

crear_ticket(request): maneja GET (muestra TicketForm() vacío) y POST (valida TicketForm(request.POST), guarda con form.save(), agrega un mensaje de éxito con messages.success y redirige al listado).

editar_ticket(request, ticket_id): obtiene el ticket con get_object_or_404. Instancia TicketForm(..., instance=ticket) tanto en GET como en POST. Al guardar con éxito, redirige al listado.

eliminar_ticket(request, ticket_id): en GET muestra una pantalla de confirmación indicando el título exacto del ticket a borrar. Solo cuando recibe POST ejecuta ticket.delete() y redirige al listado.

Templates mínimos (soporte/templates/soporte/)

No necesitas diseñar CSS complejo (puedes renderizar {{ form.as_p }} o campo por campo).

El buscador debe usar <form method="get"> (sin csrf_token).

Crear, editar y eliminar deben usar <form method="post"> e incluir {% csrf_token %}.

Muestra los mensajes flash de django.contrib.messages en el listado.

Verificación antes de la entrega

Abre DevTools → Network y comprueba que al crear/editar/eliminar ves un POST con estado 302 seguido de un GET con 200.

Presiona F5 justo después de crear un ticket y verifica que no se duplica.

Envía un formulario con un correo inválido y verifica que muestra el error de Django sin borrar lo que escribiste en los demás campos.

Reto Extra (Opcional)
Implementa una vista alternativa de edición llamada EditarTicketCBV heredando de UpdateView, en su propia URL (ej. /tickets/<int:ticket_id>/editar-cbv/), reutilizando exactamente el mismo TicketForm y el mismo template de formulario. Prepárate para explicar en clase qué líneas te ahorró la CBV frente a tu FBV.

Reglas de la práctica
Prohibido leer request.POST.get(...) o request.GET.get(...) a mano para procesar los datos de los formularios; todo debe pasar por form.cleaned_data o form.save().

Prohibido usar fields = "__all__" o exclude en el ModelForm.

Prohibido eliminar registros en una petición GET.

Conserva este proyecto limpio: sobre esta misma base trabajaremos la Parte 2 después de la clase del martes (widgets, validaciones personalizadas, archivos y AJAX).


Arranque del proyecto base
Este repositorio ya incluye la configuración del proyecto Django, el modelo `Ticket`, las rutas (`soporte/urls.py`) y el diseño base con Bootstrap (`base.html`). Solo enfócate en resolver los bloques marcados con `TODO`.

# 1. Crear y activar entorno virtual
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Generar y aplicar migraciones del modelo base
python manage.py makemigrations
python manage.py migrate

# 4. Levantar servidor local
python manage.py runserver

Abre http://127.0.0.1:8000/ en tu navegador y confirma que carga la pantalla base del listado antes de empezar.

