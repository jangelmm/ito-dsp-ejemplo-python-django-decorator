from django.http import HttpResponse  # Usaremos texto plano
from .notifiers import NotificadorEmail, DecoradorSMS, DecoradorSlack


def enviar_notificacion(request):
    mensaje = request.GET.get('mensaje', 'Mensaje por defecto')
    con_sms = request.GET.get('conSms', 'false').lower() == 'true'
    con_slack = request.GET.get('conSlack', 'false').lower() == 'true'

    # Empezamos con el componente base
    notificador_actual = NotificadorEmail()

    # Aplicamos decoradores dinámicamente
    if con_sms:
        notificador_actual = DecoradorSMS(notificador_actual)
    if con_slack:
        notificador_actual = DecoradorSlack(notificador_actual)

    # Llamamos al método en el objeto final
    resultado = notificador_actual.enviar(mensaje)

    return HttpResponse(resultado, content_type="text/plain")