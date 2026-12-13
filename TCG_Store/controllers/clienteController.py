from TCG_Store.models.clienteModel import cadastrar_cliente, buscar_cliente
from TCG_Store.controllers.helpers import ler_data, hash_cpf, exibir_erro_bd
from argon2 import PasswordHasher
import getpass
import mysql
import uuid

hasher = PasswordHasher()

def cliente_controller() -> None:
    id_uuid = str(uuid.uuid4())
    nome = input("Nome: ").strip()
    cpf = input("CPF (Somente números): ")
    email = input("E-mail: ").strip().lower()
    senha = getpass.getpass("Senha: ")
    estado = input("Estado (UF): ").strip().upper() or None
    cidade = input("Cidade: ") or None
    rua = input("Rua: ") or None
    numero = input("Número: ").strip() or None
    dt_nascimento = ler_data("Data de nascimento (DD/MM/AAAA): ")

    cpf = "".join(filter(str.isdigit, cpf))

    if (not nome) or (len(cpf) != 11) or ("@" not in email) or (not senha) or (dt_nascimento is None):
        print(">>> Dados obrigatórios inválidos.\n")
        return
    if (estado is not None) and (len(estado) != 2):
        print(">>> Estado deve ser a sigla UF com 2 letras.\n")
        return

    cpf_hash = hash_cpf(cpf)
    senha_hash = hasher.hash(senha)

    try:
        if buscar_cliente(cpf_hash, email):
            print(">>> CPF ou e-mail já cadastrado.\n")
            return

        cadastrar_cliente(id_uuid, nome, cpf_hash, email, senha_hash, estado, cidade, rua, numero, dt_nascimento)
        print(">>> Cliente cadastrado com sucesso!\n")
    except mysql.connector.Error as err:
        exibir_erro_bd(err, "cadastrar categoria")