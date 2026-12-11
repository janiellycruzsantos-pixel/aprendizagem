class Usuario:
    def __init__(self, nome_usuario, senha):
        self.nome_usuario = nome_usuario
        self.__senha = None
        self.alterar_senha(senha)

    def alterar_senha(self, nova_senha):
        if len(nova_senha) >= 8:
            self.__senha = nova_senha
            print("Senha cadastrada/alterada com sucesso.")
        else:
            print("A senha deve possuir pelo menos 8 caracteres.")

    def verificar_senha(self, senha_informada):
        if senha_informada == self.__senha:
            return "Login realizado com sucesso."
        return "login ou senha errada, tente novamente."


usuario = Usuario("ana123", "senha123")
print(usuario.verificar_senha("senha123"))
print(usuario.verificar_senha("errada"))
