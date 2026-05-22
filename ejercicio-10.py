class notificacion:
    def __init__(self, hora, app, mensaje):
        self.hora = hora
        self.app = app
        self.mensaje = mensaje

def procesar_notificaciones(cola):
    cola_aux = []
    pila_temp = []
    cont_rango_horario = 0

    hora_inicio = "11:43"
    hora_fin = "15:57"

    while len(cola) > 0:
        notif = cola.pop(0)

        if notif.app.lower() == "facebook":
            continue

        if notif.app.lower() == "twitter" and "python" in notif.mensaje.lower():
            print(f"[Twitter]: {notif.mensaje} (Hora: {notif.hora})")

        if hora_inicio <= notif.hora <= hora_fin:
            pila_temp.append(notif)
            cont_rango_horario += 1

        cola_aux.append(notif)
    
    while len(cola_aux) > 0:
        cola.append(cola_aux.pop(0))

    print(f"Cantidad de notificaciones entre {hora_inicio} y {hora_fin}: {cont_rango_horario}")
    return pila_temp

cola_1 = [
    notificacion("10:00","Facebook","nuevo mensaje"),
    notificacion("12:00","Twitter","Curso de Python"),
    notificacion("10:00","Instagram","Te dieron like"),
    notificacion("10:00","Twitter","Me gusta Python"),
    notificacion("10:00","Facebook","Te etiquetaron")
]

resultado_pila = procesar_notificaciones(cola_1)