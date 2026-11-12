class Notificacao:
    def enviar(self):
        return "Notificacao!!"


class NotificacaoEmail(Notificacao):
    def enviar(self):
        return "notificacao por email!"


class NotificacaoSMS(Notificacao):
    def enviar(self):
        return "notificacao por SMS!"


minha_notificacao = NotificacaoEmail()
minha_notificacao2 = NotificacaoSMS()
print(minha_notificacao.enviar())
print(minha_notificacao2.enviar())