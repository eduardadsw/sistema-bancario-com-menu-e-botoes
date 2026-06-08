import sqlite3
from datetime import datetime
from database import conectar_banco


def criar_conta_logica(titular, cpf, saldo):
    if len(cpf) != 11:
        return {"sucesso": False, "mensagem": "CPF precisa ter 11 dígitos!", "cor": "red"}
    if titular == "":
        return {"sucesso": False, "mensagem": "Insira um nome válido!", "cor": "red"}
    if saldo == "" or not saldo.replace('.', '', 1).isdigit():
        return {"sucesso": False, "mensagem": "Insira um saldo inicial válido!", "cor": "red"}

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute("""
                       INSERT INTO contas_bancarias (titular, saldo, cpf)
                       VALUES (?, ?, ?)
                       """, (titular, float(saldo), cpf))
        conexao.commit()
        return {"sucesso": True, "mensagem": "Conta Bancária criada com sucesso!", "cor": "green"}
    except sqlite3.IntegrityError:
        return {"sucesso": False, "mensagem": "Erro: Esse CPF já está cadastrado!", "cor": "red"}
    finally:
        conexao.close()


def confirmar_deposito_logica(titular_id, valor):
    if titular_id == "":
        return {"sucesso": False, "mensagem": "Insira o ID do titular!", "cor": "red"}
    if valor == "" or not valor.replace('.', '', 1).isdigit():
        return {"sucesso": False, "mensagem": "Insira um valor numérico válido!", "cor": "red"}

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT saldo FROM contas_bancarias WHERE id = ?", (titular_id,))
        conta = cursor.fetchone()
        if conta is None:
            return {"sucesso": False, "mensagem": "Erro: ID de titular não encontrado!", "cor": "red"}

        saldo_atual = conta[0]
        novo_saldo = saldo_atual + float(valor)
        cursor.execute("UPDATE contas_bancarias SET saldo = ? WHERE id = ?", (novo_saldo, titular_id))

        data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        cursor.execute("""
                       INSERT INTO historico_transacoes (conta_id, tipo, valor, data_hora)
                       VALUES (?, ?, ?, ?)
                       """, (titular_id, 'Deposito', float(valor), data_atual))
        conexao.commit()
        return {"sucesso": True, "mensagem": f"Depósito de R$ {valor} efetuado com sucesso!", "cor": "green"}
    except sqlite3.Error as erro:
        return {"sucesso": False, "mensagem": f"Erro no banco: {erro}", "cor": "red"}
    finally:
        conexao.close()


def confirmar_saque_logica(titular_id, valor):
    if titular_id == "":
        return {"sucesso": False, "mensagem": "Insira o ID do titular!", "cor": "red"}
    if valor == "" or not valor.replace('.', '', 1).isdigit():
        return {"sucesso": False, "mensagem": "Insira un valor numérico válido!", "cor": "red"}

    conexao = conectar_banco()
    cursor = conexao.cursor()
    try:
        cursor.execute("SELECT saldo FROM contas_bancarias WHERE id = ?", (titular_id,))
        conta = cursor.fetchone()
        if conta is None:
            return {"sucesso": False, "mensagem": "Erro: ID de titular não encontrado!", "cor": "red"}

        saldo_atual = conta[0]
        valor_saque_float = float(valor)
        if saldo_atual < valor_saque_float:
            return {"sucesso": False, "mensagem": f"Saldo insuficiente! Você tem R$ {saldo_atual:.2f}", "cor": "red"}

        novo_saldo = saldo_atual - valor_saque_float
        cursor.execute("UPDATE contas_bancarias SET saldo = ? WHERE id = ?", (novo_saldo, titular_id))

        data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        cursor.execute("""
                       INSERT INTO historico_transacoes (conta_id, tipo, valor, data_hora)
                       VALUES (?, ?, ?, ?)
                       """, (titular_id, 'Saque', valor_saque_float, data_atual))
        conexao.commit()
        return {"sucesso": True, "mensagem": f"Saque de R$ {valor} feito com sucesso!", "cor": "green"}
    except sqlite3.Error as erro:
        return {"sucesso": False, "mensagem": f"Erro no banco: {erro}", "cor": "red"}
    finally:
        conexao.close()


def buscar_cliente_logica(id_pesquisa):
    if id_pesquisa == "":
        return {"sucesso": False, "mensagem": "Digite um ID para buscar!", "cor": "red"}

    conexao = conectar_banco()
    cursor = conexao.cursor()
    cursor.execute("SELECT titular, cpf, saldo FROM contas_bancarias WHERE id = ?", (id_pesquisa,))
    conta = cursor.fetchone()
    conexao.close()

    if conta is None:
        return {"sucesso": False, "mensagem": "Conta não encontrada!", "cor": "red"}

    texto_formatado = f"👤 Nome: {conta[0]}\n💳 CPF: {conta[1]}\n💰 Saldo: R$ {conta[2]:.2f}"
    return {"sucesso": True, "mensagem": texto_formatado, "cor": "white"}
