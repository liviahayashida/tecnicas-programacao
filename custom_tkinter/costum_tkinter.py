import customtkinter as ctk
from tkinter import messagebox

ctk.set_appearance_mode("light")

def cadastrar_tarefa():
    titulo = entry_titulo.get()
    descricao = entry_descricao.get()

    if titulo.strip() == "" or descricao.strip() == "":
        messagebox.showerror("Erro", "Preencha todos os campos")
        return

    tarefa = ctk.CTkCheckBox(frame_lista, text=f"{titulo}: {descricao}", text_color="#1E293B")
    tarefa.pack(anchor="w", pady=4, padx=10)

    entry_titulo.delete(0, "end") #limpa o titulo
    entry_descricao.delete(0, "end") #limpa o titulo

janela = ctk.CTk()
janela.title("Sistema de Estudos - To do List") 
janela.geometry("380x460")
janela.configure(fg_color="#F1F5F9")

ctk.CTkLabel(
    janela, text="Título da tarefa:", text_color="#0F172A", font=("Arial", 12, "bold")
).pack(anchor="w", padx=40, pady=(20, 2))
entry_titulo = ctk.CTkEntry(janela, font=("Arial", 12), width=300)
entry_titulo.pack(padx=40)

ctk.CTkLabel(
    janela, text="Descrição da tarefa:", text_color="#0F172A", font=("Arial", 12, "bold")
).pack(anchor="w", padx=40, pady=(10, 2))
entry_descricao = ctk.CTkEntry(janela, font=("Arial", 12), width=300)
entry_descricao.pack(padx=40)

botao_cadastrar = ctk.CTkButton(
    janela,
    text="Cadastrar Tarefa",
    font=("Arial", 12, "bold"),
    fg_color="#1E3A8A",
    text_color="white",
    width=300,
    height=36,
    command=cadastrar_tarefa
)
botao_cadastrar.pack(pady=20)

# Área com rolagem onde as tarefas cadastradas aparecem
frame_lista = ctk.CTkScrollableFrame(janela, width=280, height=160, fg_color="white")
frame_lista.pack(padx=40, pady=(0, 20))

janela.mainloop()


class Pomodoro(ctk.CTk):
  def __init__(self):
    super().__init__()

    self.title("Pomodoro")
    self.geometry("300x400")
    self.resizable(False, False)

    self.work_time = 25 * 60
    self.current_time = self.work_time
    self.is_running = False
    self.timer_id = None

    # Título
    self.label_title = ctk.CTkLabel(
        self, text="Foco (Pomodoro)", font=("Arial", 22, "bold")
    )
    self.label_title.pack(pady=20)

    # Display do relógio
    self.label_timer = ctk.CTkLabel(
        self, text=self.format_time(self.current_time), font=("Arial", 48, "bold")
    )
    self.label_timer.pack(pady=30)

    # Botões
    self.botao_comecar = ctk.CTkButton(
        self, text="Iniciar", command=self.start_timer
    )
    self.botao_comecar.pack(pady=10)

    self.botao_pausar = ctk.CTkButton(
        self, text="Pausar", command=self.pause_timer
    )
    self.botao_pausar.pack(pady=10)

    self.botao_resetar = ctk.CTkButton(
        self, text="Resetar", command=self.reset_timer
    )
    self.botao_resetar.pack(pady=10)

  def format_time(self, seconds):
    mins, secs = divmod(seconds, 60)
    return f"{mins:02d}:{secs:02d}"

  def atualizar_temp(self):
    if self.is_running and self.current_time > 0:
      self.current_time -= 1
      self.label_timer.configure(text=self.format_time(self.current_time))
      self.timer_id = self.after(1000, self.atualizar_temp)
    elif self.current_time == 0:
      self.is_running = False
      self.label_title.configure(text="tempo esgotado")

  def start_timer(self):
    if not self.is_running:
      self.is_running = True
      self.update_timer()

  def pause_timer(self):
    if self.is_running:
      self.is_running = False
      if self.timer_id:
        self.after_cancel(self.timer_id)

  def reset_timer(self):
    self.pause_timer()
    self.current_time = self.work_time
    self.label_timer.configure(text=self.format_time(self.current_time))
    self.label_title.configure(text="Foco (Pomodoro)")


if __name__ == "__main__":
  app = PomodoroApp()
  app.mainloop()
