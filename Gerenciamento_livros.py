from Livro import Livro
import re



class GerenciamentoLivros:
    def __init__(self):
        self.listaLivros = []

    def emprestimo(self):
     while True:
        escolha = input("Digite sua escolha(emprestimo,sair):")
           
        if escolha == "emprestimo":
            livro_escolha = input("Digite o nome do livro:")

            encontrado = False

            for livro in self.listaLivros:
                if livro.titulo == livro_escolha:
                    encontrado = True
                    print("Emprestimo realizado com sucesso!")
                    livro.titulo = livro.titulo + ", livro emprestado"
                    break

            if not encontrado:
                print("Livro nao encontrado")

        elif escolha == "sair":
            print("Obrigado!")
            break
        else:
            print("Escolha invalida")

        
        print("\n")


    def adicionar_livros(self):
        while True:
            escolha = input("Digite sua escolha(adicionar,sair):")

            if escolha == "adicionar":
                titulo_livro = input("Digite o titulo:")
                autor_livro = input("Digite o autor(a):")
                preco_livro = float(input("Digite o preco:"))

                novo_livro = Livro(titulo_livro,autor_livro,preco_livro)
                self.listaLivros.append(novo_livro)

            elif escolha == "sair":
                print("Obrigado!")
                break
            else:
                print("Escolha invalida")

    print("\n")

    def remover_livro(self):
        while True:
            escolha = input("Digite sua escolha(remover,sair):")
            if escolha == "remover":
                livro_removido = input("Digite o titulo do livro que deseja remover")
                for livros in self.listaLivros:
                    if livros.titulo == livro_removido:
                        self.listaLivros.remove(livros)
            elif escolha == "sair":
                print("Obrigado!")
                break
            else:
                print("Escolha invalida")

    
    print("\n")

    def listar_livros(self):
        if not self.listaLivros:
            print("Nenhum livro encontrado")
        else:
            for livros in self.listaLivros:
                print(livros)

    print("\n")
    

    def buscar_por_autor(self):
      while True:
        autor = input("Digite o autor que deseja buscar (ou sair): ")

        if autor == "sair":
            break

        encontrado = False

        for livro in self.listaLivros:
            if re.search(autor, livro.autor, re.IGNORECASE):
                print(livro)
                encontrado = True
        
        if not encontrado:
            print("Autor não encontrado.")

        print("\n")


#IGNORECASE - evita problemas com maiuscula e minisculas


       
        
                  
                



            
        
    



        

        

               
               
              
                
            
            


