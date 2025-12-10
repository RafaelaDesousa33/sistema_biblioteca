from Usuario import Usuario
from Gerenciamento_livros import GerenciamentoLivros

usuario1 = Usuario("Marcos", "12345678928")
livro1 = GerenciamentoLivros()

livro1.adicionar_livros()
livro1.emprestimo()
livro1.listar_livros()
livro1.buscar_por_autor()
