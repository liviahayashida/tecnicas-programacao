class Email:
    def __init__(self, remetente, destinatario, assunto):
        self.remetente=remetente
        self.destinatario=destinatario
        self.assunto=assunto

    def enviar(self):
        return f"Destinatario(a) {self.destinatario} \nRemetente: {self.remetente} \nAssunto: {self.assunto}"

email1 = Email("Livia", "Waldinelly", "Projeto Integrador")
email2 = Email("Waldinelly", "Livia", "Teste")
print(email2.enviar())
print(email1.enviar())