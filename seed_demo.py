"""Crea un técnico demo con un par de tickets de ejemplo (para el despliegue en Render).
Cuenta demo: demo / demo1234
"""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "helpdesk.settings")
django.setup()

from django.contrib.auth.models import User  # noqa: E402
from tickets.models import Tech, Ticket, Status  # noqa: E402

user = User.objects.filter(username="demo").first()
if not user:
    user = User.objects.create_superuser("demo", "demo@demo.cl", "demo1234")
tech, _ = Tech.objects.get_or_create(user=user, defaults={"name": "Técnico", "last_name": "Demo"})
if not Ticket.objects.exists():
    abierto, _ = Status.objects.get_or_create(name="Abierto")
    for t, d in [("Impresora sin conexión", "La impresora del segundo piso no responde."),
                 ("Correo no sincroniza", "Outlook no descarga correos nuevos desde ayer.")]:
        Ticket.objects.create(title=t, description=d, tech=tech, status=abierto)
print("Datos demo listos")
