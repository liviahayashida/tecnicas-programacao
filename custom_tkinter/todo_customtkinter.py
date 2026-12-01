import customtkinter as ctk
from tkinter import messagebox #modulo responsavel pelas janelas de mensagem

ctk.set_appearance_mode("light") # Define a aparência da aplicação



#função cadastrar 
def cadastrar_tarefa():
    # Obtém os valores digitados nos campos
    titulo = campo_titulo.get()
    descricao = campo_descricao.get()

    # Verifica se os campos estão vazios
    if titulo.strip() == "" or descricao.strip() == "":
        messagebox.showerror("Erro", "Preencha todos os campos")
        return

    #caixa de seleção para tarefas
    tarefa = ctk.CTkCheckBox( #checkbox
        lista_tarefas,
        text=f"{titulo}: {descricao}",
        text_color="#1E293B"
    )

    # Adiciona a tarefa na lista
    tarefa.pack(anchor="w", pady=4, padx=10) #espaçamento vertical e horizontal

    # Limpa os campos após o cadastro
    campo_titulo.delete(0, "end")
    campo_descricao.delete(0, "end")



janela = ctk.CTk() #cria a janela principal
janela.title("Lista de Tarefas")#define o título da janela
janela.geometry("400x460")#define largura e altura
janela.configure(fg_color="#F1F5F9") #define a cor de fundo



#cria um Frame para organizar os componentes
painel_esquerda = ctk.CTkFrame(
    janela,
    fg_color="transparent"
)

# Posiciona o painel na janela
painel_esquerda.pack(
    fill="both", #informa quais possições o painel pode ocupar
    expand=True, #permite que use o espaço disponível na janela
    padx=20, #espaçamento horizontal e vertical
    pady=20
)

#titulo da tarefa
#label: texto que identifica o campo
ctk.CTkLabel(
    painel_esquerda,
    text="Titulo da tarefa: ",
    text_color="#0F172A",
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 2))

#Entry: campo para digitação
campo_titulo = ctk.CTkEntry(
    painel_esquerda,
    font=("Arial", 12),
    width=300
)
campo_titulo.pack(anchor="w")


#descrição da tarefa
ctk.CTkLabel(
    painel_esquerda,
    text="Descrição da tarefa:",
    text_color="#0F172A",
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(10, 2))

campo_descricao = ctk.CTkEntry(
    painel_esquerda,
    font=("Arial", 12),
    width=300
)
campo_descricao.pack(anchor="w")



#botão cadastro
botao_cadastrar = ctk.CTkButton(
    painel_esquerda, #componente pai
    text="Cadastrar Tarefa",
    font=("Arial", 12, "bold"),
    fg_color="#1E3A8A",
    text_color="white",
    width=300,
    height=36,

    # Executa a função ao clicar no botão
    command=cadastrar_tarefa #chama função
)

botao_cadastrar.pack(anchor="w", pady=15)



#lista de tarefas
lista_tarefas = ctk.CTkScrollableFrame( #área com rolagem para armazenar as tarefas
    painel_esquerda,
    width=300,
    height=180,
    fg_color="white"
)

lista_tarefas.pack(anchor="w")

janela.mainloop()# Mantém a janela aberta