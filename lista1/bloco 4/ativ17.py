class DocumentoPDF:
    def imprimir(self):
        return "seu documento pdf esta sendo impresso"


class DocumentoWord:
    def imprimir(self):
        return "seu documento em Word esta sendo impresso"


def imprimir_documento(documento):
    print(documento.imprimir())


meu_documento = DocumentoPDF()
meu_documento2 = DocumentoWord()
imprimir_documento(meu_documento)
imprimir_documento(meu_documento2)