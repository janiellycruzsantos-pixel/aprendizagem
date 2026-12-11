from abc import ABC, abstractmethod


class Notificacao(ABC):
    @abstractmethod
    def enviar(self, mensagem):
        pass


class NotificacaoEmail(Notificacao):
    def enviar(self, mensagem):
        return f"E-mail enviado: {mensagem}"


class NotificacaoSMS(Notificacao):
    def enviar(self, mensagem):
        return f"SMS enviado: {mensagem}"


class NotificacaoPush(Notificacao):
    def enviar(self, mensagem):
        return f"Notificação push enviada: {mensagem}"


email = NotificacaoEmail()
sms = NotificacaoSMS()
push = NotificacaoPush()
print(email.enviar("Seu cadastro foi aprovado."))
print(sms.enviar("Seu código é 1234."))
print(push.enviar("Você tem uma nova mensagem."))
