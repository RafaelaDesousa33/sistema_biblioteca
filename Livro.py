"""
✔ Sistema de Biblioteca

Classes:

Livro

Usuario

Funções:

empréstimo

"""

class Livro:
    def __init__(self,titulo,autor,preco):
        self.__titulo = titulo
        self.__autor = autor
        self.__preco = preco
       

    def __str__(self):
        return f"titulo:{self.__titulo}, autor:{self.__autor}, preco:{self.__preco}"
    
    #metodos getters
    @property
    def titulo(self):
        return self.__titulo
    
    @property
    def autor(self):
        return self.__autor
    
    @property
    def preco(self):
        return self.__preco
    
    #metodos setters
    @titulo.setter
    def titulo(self,novo_titulo):
        if len(novo_titulo) > 0 and isinstance(novo_titulo, str):
            self.__titulo = novo_titulo
        else:
            print("Digite um titulo valido")

    @autor.setter
    def autor(self,novo_autor):
        if len(novo_autor) > 0 and isinstance(novo_autor,str):
            self.__autor = novo_autor
        else:
            print("Digite um autor valido")

    @preco.setter
    def preco(self,novo_preco):
        if novo_preco > 0 and isinstance(novo_preco,(float,int)):
            self.__preco = novo_preco
        else:
            print("Digite um preco valido")

   

    
    