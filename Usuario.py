class Usuario:
    def __init__(self,nome,cpf):
        self.__nome = nome
        self.__cpf = cpf

    def __str__(self):
        return f"nome:{self.__nome}, cpf:{self.__cpf}"
    
    #metodos getters
    @property
    def nome(self):
        return self.__nome
    
    @property
    def cpf(self):
        return self.__cpf
    
    #metodos setters
    @nome.setter
    def nome(self,novo_nome):
        if len(novo_nome) > 0 and isinstance(novo_nome,str):
            self.__nome = novo_nome
        else:
            print("Digite um nome valido")

    @cpf.setter
    def cpf(self,novo_cpf):
        if len(novo_cpf) == 11 and novo_cpf.isdigit():
            self.__cpf = novo_cpf
        else:
            print("Digite um cpf valido")

    def exibir_dados(self):
        print("Usuario:" , self.nome, "cpf:" , self.cpf)


