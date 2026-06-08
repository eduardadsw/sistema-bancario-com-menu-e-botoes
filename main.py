import customtkinter as ctk
from database import conectar_banco
import funcoes as fn

# Inicializa o banco de dados
conectar_banco()

# Configuração aparência
ctk.set_appearance_mode('dark')

app = ctk.CTk()
app.title('Banco Y')
app.geometry('400x400')
app.resizable(False, False)

# Funções de Troca de Ecrãs e Ações Locais
def ir_para_cadastro():
    frame_menu.pack_forget()
    frame_cadastro.pack(pady=20)

def voltar_para_menu():
    frame_cadastro.pack_forget()
    frame_operacoes.pack_forget()
    frame_deposito.pack_forget()
    frame_saque.pack_forget()
    frame_pesquisa.pack_forget()
    frame_menu.pack(pady=20)

def ir_operacoes():
    frame_deposito.pack_forget()
    frame_saque.pack_forget()
    frame_menu.pack_forget()
    frame_operacoes.pack(pady=20)

def deposito():
    frame_operacoes.pack_forget()
    frame_deposito.pack(pady=20)

def saque():
    frame_operacoes.pack_forget()
    frame_saque.pack(pady=20)

def ir_pesquisa():
    frame_menu.pack_forget()
    frame_pesquisa.pack(pady=20)

# Funções Ponte para executar a lógica do 'funcoes.py'
def acao_criar_conta():
    res = fn.criar_conta_logica(campo_titular.get(), campo_cpf.get(), saldo_inicial.get())
    resultado_cadastro.configure(text=res["mensagem"], text_color=res["cor"])
    if res["sucesso"]:
        campo_titular.delete(0, 'end')
        campo_cpf.delete(0, 'end')
        saldo_inicial.delete(0, 'end')

def acao_depositar():
    res = fn.confirmar_deposito_logica(titular_deposito.get(), valor_deposito.get())
    resultado_deposito.configure(text=res["mensagem"], text_color=res["cor"])
    if res["sucesso"]:
        titular_deposito.delete(0, 'end')
        valor_deposito.delete(0, 'end')

def acao_sacar():
    res = fn.confirmar_saque_logica(titular_saque.get(), valor_saque.get())
    resultado_saque.configure(text=res["mensagem"], text_color=res["cor"])
    if res["sucesso"]:
        titular_saque.delete(0, 'end')
        valor_saque.delete(0, 'end')

def acao_buscar():
    res = fn.buscar_cliente_logica(campo_pesquisa.get())
    resultado_pesquisa.configure(text=res["mensagem"], text_color=res["cor"])


# Inicialização dos Frames
frame_menu = ctk.CTkFrame(app, fg_color="transparent")
frame_menu.pack(pady=20)
frame_cadastro = ctk.CTkFrame(app, fg_color="transparent")
frame_operacoes = ctk.CTkFrame(app, fg_color="transparent")
frame_deposito = ctk.CTkFrame(app, fg_color="transparent")
frame_saque = ctk.CTkFrame(app, fg_color="transparent")
frame_pesquisa = ctk.CTkFrame(app, fg_color="transparent")

# --- MENU ---
titulo_menu = ctk.CTkLabel(frame_menu, text='Bem-vindo(a) ao Banco Y', font=ctk.CTkFont(size=20))
titulo_menu.pack(pady=30)
btn_opcao1 = ctk.CTkButton(frame_menu, text='1. Criar Nova Conta', command=ir_para_cadastro, width=200, height=40)
btn_opcao1.pack(pady=10)
btn_opcao2 = ctk.CTkButton(frame_menu, text='2. Operações', command=ir_operacoes, width=200, height=40)
btn_opcao2.pack(pady=10)
btn_opcao3 = ctk.CTkButton(frame_menu, text='3. Pesquisar Cliente', command=ir_pesquisa, width=200, height=40)
btn_opcao3.pack(pady=10)

# --- CADASTRO ---
nova_conta = ctk.CTkLabel(frame_cadastro, text='Abra uma Nova Conta: ')
nova_conta.pack(pady=10)
campo_titular = ctk.CTkEntry(frame_cadastro, placeholder_text='Nome Completo do Titular')
campo_titular.pack(pady=10)
campo_cpf = ctk.CTkEntry(frame_cadastro, placeholder_text='CPF(Apenas 11 números)')
campo_cpf.pack(pady=10)
saldo_inicial = ctk.CTkEntry(frame_cadastro, placeholder_text='Saldo inicial')
saldo_inicial.pack(pady=10)
botao_login = ctk.CTkButton(frame_cadastro, text='Criar conta', command=acao_criar_conta)
botao_login.pack(pady=10)
resultado_cadastro = ctk.CTkLabel(frame_cadastro, text='', pady=10)
resultado_cadastro.pack(pady=10)
btn_voltar = ctk.CTkButton(frame_cadastro, text='Voltar ao menu', command=voltar_para_menu, width=200, height=40)
btn_voltar.pack(pady=10)

# --- SELECÇÃO OPERAÇÕES ---
operacoes = ctk.CTkLabel(frame_operacoes, text='Deseja fazer um Depósito ou saque?')
operacoes.pack(pady=10)
btn_deposito = ctk.CTkButton(frame_operacoes, text='1. Depósito', command=deposito, width=200, height=40)
btn_deposito.pack(pady=10)
btn_saque = ctk.CTkButton(frame_operacoes, text='2. Saque', command=saque, width=200, height=40)
btn_saque.pack(pady=10)
btn_voltar_op = ctk.CTkButton(frame_operacoes, text='Voltar ao menu', command=voltar_para_menu, width=200, height=40)
btn_voltar_op.pack(pady=10)

# --- DEPÓSITO ---
titulo_deposito = ctk.CTkLabel(frame_deposito, text='Depósito:', font=ctk.CTkFont(size=20))
titulo_deposito.pack(pady=10)
titular_deposito = ctk.CTkEntry(frame_deposito, placeholder_text='ID do Titular')
titular_deposito.pack(pady=10)
valor_deposito = ctk.CTkEntry(frame_deposito, placeholder_text='Informe o valor')
valor_deposito.pack(pady=10)
resultado_deposito = ctk.CTkLabel(frame_deposito, text='')
resultado_deposito.pack(pady=5)
botao_depositar = ctk.CTkButton(frame_deposito, text='Depositar', command=acao_depositar)
botao_depositar.pack(pady=10)
btn_voltar_dep = ctk.CTkButton(frame_deposito, text='Voltar às Operações', command=ir_operacoes, fg_color="gray")
btn_voltar_dep.pack(pady=10)

# --- SAQUE ---
titulo_saque = ctk.CTkLabel(frame_saque, text='Saque:', font=ctk.CTkFont(size=20))
titulo_saque.pack(pady=10)
titular_saque = ctk.CTkEntry(frame_saque, placeholder_text='ID do Titular')
titular_saque.pack(pady=10)
valor_saque = ctk.CTkEntry(frame_saque, placeholder_text='Informe o valor')
valor_saque.pack(pady=10)
resultado_saque = ctk.CTkLabel(frame_saque, text='')
resultado_saque.pack(pady=5)
botao_saque = ctk.CTkButton(frame_saque, text='Sacar', command=acao_sacar)
botao_saque.pack(pady=10)
btn_voltar_saq = ctk.CTkButton(frame_saque, text='Voltar às Operações', command=ir_operacoes, fg_color="gray")
btn_voltar_saq.pack(pady=10)

# --- PESQUISA ---
titulo_pesquisa = ctk.CTkLabel(frame_pesquisa, text='Pesquisar Conta:', font=ctk.CTkFont(size=20))
titulo_pesquisa.pack(pady=10)
campo_pesquisa = ctk.CTkEntry(frame_pesquisa, placeholder_text='Digite o ID do Titular')
campo_pesquisa.pack(pady=10)
botao_buscar = ctk.CTkButton(frame_pesquisa, text='Buscar', command=acao_buscar)
botao_buscar.pack(pady=10)
resultado_pesquisa = ctk.CTkLabel(frame_pesquisa, text='', font=ctk.CTkFont(size=14))
resultado_pesquisa.pack(pady=15)
btn_voltar_pesq = ctk.CTkButton(frame_pesquisa, text='Voltar ao Menu', command=voltar_para_menu, fg_color="gray")
btn_voltar_pesq.pack(pady=10)

app.mainloop()
