import customtkinter as ctk
import time

# Configurações de tema iniciais
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

# Variável de controle global
calculo_realizado = False

def limpar_janela():
    """Remove todos os componentes atuais da janela."""
    for componente in app.winfo_children():
        componente.destroy()

def alternar_tema():
    """Alterna entre modo claro e escuro baseado no estado do switch."""
    if switch_tema.get() == 1:
        ctk.set_appearance_mode("light")
    else:
        ctk.set_appearance_mode("dark")

# --- FUNÇÕES DA CALCULADORA ---
def calcular():
    global calculo_realizado
    try:
        # Reset do progresso e erro
        progresso.set(0)
        label_erro_calc.configure(text="")
        
        n1 = float(entry1.get())
        n2 = float(entry2.get())
        operacao = combo_operacao.get()

        # Simulação de carregamento (Progressbar)
        for i in range(1, 11):
            time.sleep(0.05)
            progresso.set(i / 10)
            app.update_idletasks()

        # Lógica das operações
        if operacao == "Soma (+)":
            res = n1 + n2
        elif operacao == "Subtração (-)":
            res = n1 - n2
        elif operacao == "Multiplicação (*)":
            res = n1 * n2
        elif operacao == "Divisão (/)":
            if n2 == 0: raise ZeroDivisionError
            res = n1 / n2

        resultado_calc.configure(text=f"Resultado: {res}", text_color="white")
        calculo_realizado = True
    except ZeroDivisionError:
        resultado_calc.configure(text="Erro: Divisão por zero!", text_color="red")
        calculo_realizado = False
    except:
        resultado_calc.configure(text="Erro: Dados inválidos!", text_color="red")
        calculo_realizado = False

def abrir_calculadora():
    global calculo_realizado
    calculo_realizado = False 
    limpar_janela()
    app.geometry("450x600")
    
    ctk.CTkLabel(app, text="Calculadora Avançada", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=20)

    # Implementação do Combobox
    ctk.CTkLabel(app, text="Selecione a operação:").pack()
    global combo_operacao
    combo_operacao = ctk.CTkComboBox(app, values=["Soma (+)", "Subtração (-)", "Multiplicação (*)", "Divisão (/)"])
    combo_operacao.set("Soma (+)")
    combo_operacao.pack(pady=10)

    global entry1, entry2, resultado_calc, label_erro_calc, progresso
    entry1 = ctk.CTkEntry(app, placeholder_text="Número 1")
    entry1.pack(pady=5)
    entry2 = ctk.CTkEntry(app, placeholder_text="Número 2")
    entry2.pack(pady=5)

    # Implementação da Progressbar
    progresso = ctk.CTkProgressBar(app, width=200)
    progresso.set(0)
    progresso.pack(pady=15)

    botao_somar = ctk.CTkButton(app, text="Calcular", command=calcular)
    botao_somar.pack(pady=10)

    resultado_calc = ctk.CTkLabel(app, text="Resultado: -")
    resultado_calc.pack(pady=10)

    label_erro_calc = ctk.CTkLabel(app, text="", text_color="yellow")
    label_erro_calc.pack()

    def validar_e_ir_avaliacao():
        if calculo_realizado:
            abrir_avaliacao()
        else:
            label_erro_calc.configure(text="Atenção: Realize um cálculo antes de prosseguir!")

    btn_proximo = ctk.CTkButton(app, text="Próximo", width=100, command=validar_e_ir_avaliacao)
    btn_proximo.pack(side="bottom", anchor="se", padx=20, pady=20)

# --- JANELA DE AVALIAÇÃO ---
def abrir_avaliacao():
    limpar_janela()
    app.geometry("400x450")
    
    ctk.CTkLabel(app, text="O quanto o cálculo te ajudou?", font=ctk.CTkFont(size=18)).pack(pady=30)

    slider = ctk.CTkSlider(app, from_=1, to=10, number_of_steps=9)
    slider.set(5)
    slider.pack(pady=10, padx=40)
    
    label_valor = ctk.CTkLabel(app, text="Nota: 5")
    label_valor.pack()
    slider.configure(command=lambda v: label_valor.configure(text=f"Nota: {int(v)}"))

    frame_botoes = ctk.CTkFrame(app, fg_color="transparent")
    frame_botoes.pack(side="bottom", fill="x", padx=20, pady=20)

    ctk.CTkButton(frame_botoes, text="Voltar", width=100, command=abrir_calculadora).pack(side="left")
    ctk.CTkButton(frame_botoes, text="Próximo", width=100, command=abrir_perguntas).pack(side="right")

# --- JANELA DE PERGUNTAS ---
def abrir_perguntas():
    limpar_janela()
    app.geometry("450x550")

    label_p1 = ctk.CTkLabel(app, text="A resposta foi útil?")
    label_p1.pack(pady=(20, 5))
    var_p1 = ctk.StringVar(value="")
    f1 = ctk.CTkFrame(app, fg_color="transparent")
    f1.pack()
    ctk.CTkRadioButton(f1, text="Não", variable=var_p1, value="Não").pack(side="left", padx=10)
    ctk.CTkRadioButton(f1, text="Talvez", variable=var_p1, value="Talvez").pack(side="left", padx=10)
    ctk.CTkRadioButton(f1, text="Sim", variable=var_p1, value="Sim").pack(side="left", padx=10)

    label_p2 = ctk.CTkLabel(app, text="Recomendaria esse sistema?")
    label_p2.pack(pady=(20, 5))
    var_p2 = ctk.StringVar(value="")
    f2 = ctk.CTkFrame(app, fg_color="transparent")
    f2.pack()
    ctk.CTkRadioButton(f2, text="Não", variable=var_p2, value="Não").pack(side="left", padx=10)
    ctk.CTkRadioButton(f2, text="Talvez", variable=var_p2, value="Talvez").pack(side="left", padx=10)
    ctk.CTkRadioButton(f2, text="Sim", variable=var_p2, value="Sim").pack(side="left", padx=10)

    ctk.CTkFrame(app, height=2, fg_color="gray").pack(fill="x", padx=40, pady=30)

    var_check = ctk.BooleanVar(value=False)
    ctk.CTkCheckBox(app, text="Autorizo o uso das informações para melhoria.", variable=var_check).pack(pady=10, padx=20)

    label_erro_final = ctk.CTkLabel(app, text="", text_color="red", wraplength=350)
    label_erro_final.pack(pady=5)

    def validar_final():
        if not var_p1.get() or not var_p2.get():
            label_erro_final.configure(text="Responda todas as perguntas!")
        elif not var_check.get():
            label_erro_final.configure(text="Marque a autorização para finalizar.")
        else:
            abrir_agradecimento()

    frame_botoes = ctk.CTkFrame(app, fg_color="transparent")
    frame_botoes.pack(side="bottom", fill="x", padx=20, pady=20)

    ctk.CTkButton(frame_botoes, text="Voltar", width=100, command=abrir_avaliacao).pack(side="left")
    ctk.CTkButton(frame_botoes, text="Próximo", width=100, command=validar_final).pack(side="right")

# --- AGRADECIMENTO ---
def abrir_agradecimento():
    limpar_janela()
    app.geometry("400x300")
    ctk.CTkLabel(app, text="Muito obrigado!", font=ctk.CTkFont(size=22, weight="bold")).pack(expand=True)
    ctk.CTkLabel(app, text="Sua avaliação foi enviada com sucesso.").pack(expand=True)

# --- LOGIN INICIAL ---
def validar_login():
    if entry_user.get() == "admin" and entry_pass.get() == "12345":
        label_msg.configure(text="Entrada concedida", text_color="green")
        app.after(1000, abrir_calculadora)
    else:
        label_msg.configure(text="Usuário ou senha incorreta", text_color="red")

app = ctk.CTk()
app.geometry("400x450")
app.title("Sistema de Cálculos")

# Implementação do Switch de Tema (Modo Claro/Escuro)
global switch_tema
switch_tema = ctk.CTkSwitch(app, text="Modo Claro", command=alternar_tema)
switch_tema.pack(pady=10, anchor="ne", padx=10)

ctk.CTkLabel(app, text="Login de Acesso", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=20)

entry_user = ctk.CTkEntry(app, placeholder_text="Usuário")
entry_user.pack(pady=10)
entry_pass = ctk.CTkEntry(app, placeholder_text="Senha", show="*")
entry_pass.pack(pady=10)

ctk.CTkButton(app, text="Validar", command=validar_login).pack(pady=20)
label_msg = ctk.CTkLabel(app, text="")
label_msg.pack()

app.mainloop()