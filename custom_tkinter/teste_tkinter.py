import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("light")

tempo_foco =10*60
tempo_atual = tempo_foco
rodando = False
id_temporizador = None

#to do

#adiciona a tarefa
def cadastrar_tarefa():
    titulo = campo_titulo.get()
    descricao = campo_descricao.get()

    if titulo.strip() == "" or descricao.strip() == "": #resposta de erro
        messagebox.showerror("Erro", "Preencha todos os campos")
        return

    tarefa = ctk.CTkCheckBox(lista_tarefas, text=f"{titulo}: {descricao}", text_color="#1E293B")
    tarefa.pack(anchor="w", pady=4, padx=10)

    campo_titulo.delete(0, "end")
    campo_descricao.delete(0, "end")

def formatar_tempo(segundos):
    minutos, segs = divmod(segundos, 60)
    return f"{minutos:02d}:{segs:02d}"

def atualizar_tempo():
    global tempo_atual, rodando, id_temporizador
    if rodando and tempo_atual > 0:
        tempo_atual -= 1
        texto_relogio.configure(text=formatar_tempo(tempo_atual))
        id_temporizador = janela.after(1000, atualizar_tempo)
    elif tempo_atual == 0:
        rodando = False
        texto_titulo.configure(text="Tempo Esgotado")

def iniciar_tempo(): #funcao que inicializa o tempo
    global rodando #acessa a variavel rodando (de fora da função)
    if not rodando: 
        rodando = True
        atualizar_tempo() #atualiza a funcao caso ela nao esteja rodando

def pausar_tempo(): #funcao de pausar o tempo
    global rodando, id_temporizador
    if rodando: #atualiza para pausado
        rodando = False
        if id_temporizador:
            janela.after_cancel(id_temporizador)

def reiniciar_tempo(): #funcao de reiniciar o tempo
    global tempo_atual
    pausar_tempo()
    tempo_atual = tempo_foco
    texto_relogio.configure(text=formatar_tempo(tempo_atual))
    texto_titulo.configure(text="Foco (Pomodoro)")

janela = ctk.CTk()
janela.title("Sistema de Estudos - Lista de Tarefas e Pomodoro")
janela.geometry("720x460")
janela.configure(fg_color="#F1F5F9")

painel_esquerda = ctk.CTkFrame(janela, fg_color="transparent")
painel_esquerda.pack(side="left", fill="both", expand=True, padx=20, pady=20)

ctk.CTkLabel(
    painel_esquerda, text="Título da tarefa:", text_color="#0F172A", font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 2))
campo_titulo = ctk.CTkEntry(painel_esquerda, font=("Arial", 12), width=300)
campo_titulo.pack(anchor="w")

ctk.CTkLabel(
    painel_esquerda, text="Descrição da tarefa:", text_color="#0F172A", font=("Arial", 12, "bold")
).pack(anchor="w", pady=(10, 2))
campo_descricao = ctk.CTkEntry(painel_esquerda, font=("Arial", 12), width=300)
campo_descricao.pack(anchor="w")

botao_cadastrar = ctk.CTkButton(
    painel_esquerda,
    text="Cadastrar Tarefa",
    font=("Arial", 12, "bold"),
    fg_color="#1E3A8A",
    text_color="white",
    width=300,
    height=36,
    command=cadastrar_tarefa
)
botao_cadastrar.pack(anchor="w", pady=15)

lista_tarefas = ctk.CTkScrollableFrame(painel_esquerda, width=280, height=180, fg_color="white")
lista_tarefas.pack(anchor="w")

painel_direita = ctk.CTkFrame(janela, fg_color="white", corner_radius=12)
painel_direita.pack(side="right", fill="both", expand=True, padx=(0, 20), pady=20)

texto_titulo = ctk.CTkLabel(
    painel_direita, text="Foco (Pomodoro)", text_color="#0F172A", font=("Arial", 22, "bold")
)
texto_titulo.pack(pady=(35, 10))

texto_relogio = ctk.CTkLabel(
    painel_direita, text=formatar_tempo(tempo_atual), text_color="#1E3A8A", font=("Arial", 52, "bold")
)
texto_relogio.pack(pady=25)

botao_iniciar = ctk.CTkButton(
    painel_direita, text="Iniciar", fg_color="#1E3A8A", font=("Arial", 12, "bold"), width=180, command=iniciar_tempo
)
botao_iniciar.pack(pady=6)

botao_pausar = ctk.CTkButton(
    painel_direita, text="Pausar", fg_color="#475569", font=("Arial", 12, "bold"), width=180, command=pausar_tempo
)
botao_pausar.pack(pady=6)

botao_reiniciar = ctk.CTkButton(
    painel_direita, text="Reiniciar", fg_color="#94A3B8", text_color="#0F172A", font=("Arial", 12, "bold"), width=180, command=reiniciar_tempo
)
botao_reiniciar.pack(pady=6)
janela.mainloop()