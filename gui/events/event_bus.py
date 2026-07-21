"""
event_bus.py

Implementa un canal de comunicación desacoplado tipo Publish/Subscribe.

Este módulo es el "puerto USB" del framework: es el único mecanismo
permitido para que la GUI y el proyecto que la utiliza intercambien
información, sin que ninguno de los dos conozca al otro directamente.

Responsabilidad única: transportar mensajes (eventos) entre quien los
publica y quien los escucha. No sabe nada de pantallas, widgets ni
lógica de negocio.
"""

from typing import Any, Callable, Dict, List

# Tipo de las funciones que pueden suscribirse a un evento.
# Reciben un único argumento: el payload publicado junto al evento.
EventCallback = Callable[[Any], None]


class EventBus:
    """Bus de eventos interno del framework.

    Permite que distintas partes de una aplicación se comuniquen sin
    conocerse entre sí, mediante nombres de evento (strings) y payloads
    arbitrarios.

    Ejemplo de uso:
        bus = EventBus()
        bus.subscribe("login_clicked", mi_callback)
        bus.publish("login_clicked", {"user": "ana"})
        bus.unsubscribe("login_clicked", mi_callback)
    """

    def __init__(self) -> None:
        """Inicializa el registro interno de suscriptores."""
        self._subscribers: Dict[str, List[EventCallback]] = {}

    def subscribe(self, event_name: str, callback: EventCallback) -> None:
        """Registra un callback para que sea invocado cuando se publique
        un evento con el nombre indicado.

        Args:
            event_name: Nombre identificador del evento.
            callback: Función que recibirá el payload publicado.
        """
        self._subscribers.setdefault(event_name, [])
        if callback not in self._subscribers[event_name]:
            self._subscribers[event_name].append(callback)

    def unsubscribe(self, event_name: str, callback: EventCallback) -> None:
        """Elimina un callback previamente suscrito a un evento.

        No lanza error si el evento o el callback no existen: desuscribirse
        de algo que ya no está suscrito es una operación segura e idempotente.

        Args:
            event_name: Nombre identificador del evento.
            callback: Función a eliminar de la lista de suscriptores.
        """
        callbacks = self._subscribers.get(event_name)
        if callbacks and callback in callbacks:
            callbacks.remove(callback)

    def publish(self, event_name: str, payload: Any = None) -> None:
        """Notifica a todos los suscriptores de un evento.

        Args:
            event_name: Nombre identificador del evento.
            payload: Dato arbitrario que se entrega a cada callback.

        Nota:
            Se itera sobre una copia de la lista de callbacks para evitar
            errores si algún suscriptor se desuscribe a sí mismo durante
            la notificación.
        """
        callbacks = self._subscribers.get(event_name, [])
        for callback in list(callbacks):
            callback(payload)
