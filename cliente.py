class Cliente:

    def __init__(self, cpf, nome):
        self.__cpf = cpf
        self.__nome = nome
        self.__ativo = True
    
    def alterar_nome(self, novo_nome):
        self.__nome = novo_nome

    def desativar(self):
        self.__ativo = False

    def reativar(self):
        self.__ativo = True

    @property
    def ativo(self):
        return self.__ativo
