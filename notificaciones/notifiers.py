from abc import ABC, abstractmethod

# 1. Componente (Interfaz)
class Notificador(ABC):
    @abstractmethod
    def enviar(self, mensaje: str) -> str:
        pass

# 2. Componente Concreto
class NotificadorEmail(Notificador):
    def enviar(self, mensaje: str) -> str:
        return f"Enviando por Email: '{mensaje}'"

# 3. Decorador Base
class NotificadorDecorador(Notificador):
    def __init__(self, notificador: Notificador):
        self._notificador_envuelto = notificador

    def enviar(self, mensaje: str) -> str:
        return self._notificador_envuelto.enviar(mensaje) # Delega

# 4. Decoradores Concretos
class DecoradorSMS(NotificadorDecorador):
    def enviar(self, mensaje: str) -> str:
        resultado_base = super().enviar(mensaje)
        # Añade funcionalidad SMS
        return f"{resultado_base}\n + Enviando también por SMS: '{mensaje}'"

class DecoradorSlack(NotificadorDecorador):
    def enviar(self, mensaje: str) -> str:
        resultado_base = super().enviar(mensaje)
        # Añade funcionalidad Slack
        return f"{resultado_base}\n + Enviando también por Slack: '{mensaje}'"