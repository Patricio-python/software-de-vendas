import database as db
from sqlcipher3 import dbapi2 as sqlite3
from datetime import datetime

########### MODIFICAR FUNÇÕES READ #########

def insert(tabela:str, colunas:str,values:tuple):
    
    #Abre a conexão com o banco de dados
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    colunas_str=", ".join(colunas)
    placeholders = ", ".join(["?"] * len(values))
    query = f"INSERT INTO {tabela} ({colunas_str}) VALUES ({placeholders})"
    #Tenta inserir os valores no banco de dados e retorna informação que cliente foi cadastrado
    try:
        cursor.execute(query,values)
        conn.commit()
        return f"Cadastro de {tabela} concluido com sucesso"

    #Se falhar é realizado um rollback para segurança e retorna informação sobre o erro
    except Exception as e:
        conn.rollback()
        return f"Erro ao adicionar {tabela}\nErro: {e}"

    #Finaliza com o fechamento da conexão com o banco de dados
    finally:
        conn.close()

def read(tabela:str,colunas:str,id:int):
    
        #Abre a conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)
    
        ID=f"id{tabela}"
        query = f"SELECT {colunas} FROM {tabela} WHERE {ID}=?"
        values = (id,)
        #Tenta inserir os valores no banco de dados e retorna informação que cliente foi cadastrado
        try:
            cursor.execute(query,values)
            dados=cursor.fetchone()
            return dados
    
        #Se falhar é realizado um rollback para segurança e retorna informação sobre o erro
        except Exception as e:
            conn.rollback()
            return f"Erro ao Procurar {tabela}\nErro: {e}"
    
        #Finaliza com o fechamento da conexão com o banco de dados
        finally:
            conn.close()

class Cliente:
    def __init__(self,id:int,nome:str,sobrenome:str,cpf:str,telefone:str):
        self.id=id
        self.nome=nome
        self.sobrenome=sobrenome
        self.cpf=cpf
        self.telefone=telefone

    def create(nome:str,sobrenome:str,cpf:str,telefone:str)->str:
        colunas = ("nome", "sobrenome", "cpf", "telefone")
        valores = (nome, sobrenome, cpf, telefone)
        response=insert("Cliente",colunas,valores)
        return response
    
    def read(id:int)->object:
        ("Usando a ID de um cliente irá retornar os dados desse cliente como Objeto 'clt_dados' ")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados do cliente no banco de dados usando a ID fornecida, e retorna os dados como obejto 'clt_dados'
        try:
            cursor.execute("SELECT idCliente,nome,sobrenome,cpf,telefone FROM Cliente WHERE idCliente=?", (str(id)))
            dados=cursor.fetchone()
            clt_dados=Cliente(dados[0],dados[1],dados[2],dados[3],dados[4])
            return clt_dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(id:int,nome:str,sobrenome:str,cpf:str,telefone:str):
        ("Usado para atualizar um Cliente no banco de dados.\n\n"
        "Selecione a ID do cliente que será atualizado.\n\n"
        'Utilize "" para os campos que não serão alterados e use string para os campos a serem alterados\n\n'
        'EX: Cliente.update( 4, "" , "" , 969.858.747-31 , (99)98080-6060)\n\n'
        'No exemplo apenas os campos de cpf e de telefone serão alterados no cliente com ID=4')

        #Busca as informações atuais do cliente no banco de dados e salva como objeto temp
        temp=Cliente.read(id)

        #Faz as alterações no Obejto temp se os campos não estiverem vazios na função
        #Se os campos estiverem "" não haverá mudanças e os valores permaneceram o mesmo de quando recuperados
        # pelo banco d dados
        if nome!="":
            temp.nome=nome
        if sobrenome!="":
            temp.sobrenome=sobrenome
        if cpf!="":
            temp.cpf=cpf
        if telefone!="":
            temp.telefone=telefone
        
        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar o banco de dados com o Objeto temp utlizando a ID fornecida na função,
        # retornando a informação de que foi bem sucedido
        try:
            cursor.execute("UPDATE Cliente SET nome=?, sobrenome=?, cpf=?, telefone=? WHERE idCliente=?", (temp.nome,temp.sobrenome,temp.cpf,temp.telefone,id))
            conn.commit()
            return f"Cliente {temp.nome} Atualizado com sucesso"
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao Atualizar no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(id: int) -> str:
        """Utilizado para deletar do banco de dados os dados do cliente com a ID selecionada"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do cliente com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Cliente WHERE idCliente=?", (str(id)))
            conn.commit()
            return f"Cliente com o ID: {id} deletado com sucesso"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

    def listar():

        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)  

        cursor.execute("SELECT idCliente, nome, sobrenome, telefone FROM Cliente")
        dados=cursor.fetchall()
        return dados

    def cpf_Check(cpf):

        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)  

        cursor.execute("SELECT nome FROM Cliente WHERE cpf=?",(cpf,))
        dados=cursor.fetchall()
        return dados

    def lastrow():
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)  

        cursor.execute("SELECT idCliente FROM Cliente ORDER BY idCliente DESC LIMIT 1")
        id=cursor.fetchall()
        return id
            
class Endereco:
    def __init__(self,id:int,endereco:str,numero:str,complemento:str,bairro:str,cep:str,idCliente:int):
        self.id=id
        self.endereco=endereco
        self.numero=numero
        self.complemento=complemento
        self.bairro=bairro
        self.cep=cep
        self.idCliente=idCliente

    def create(endereco:str,numero:str,complemento:str,bairro:str,cep:str,idCliente:int)->str:
        colunas = ("endereco", "numero", "complemento", "bairro", "cep", "idCliente")
        valores = (endereco, numero, complemento, bairro, cep, idCliente)
        response=insert("Endereco",colunas,valores)
        return response        

    def update(endereco:str,numero:str,complemento:str,bairro:str,cep:str,idCliente:int):
        ("Usado para atualizar um Endereco no banco de dados.\n\n"
        "Selecione a ID do cliente que será atualizado.\n\n"
        'Utilize "" para os campos que não serão alterados e use string para os campos a serem alterados\n\n'
        'EX: Cliente.update( "", "" , "" , "Municipal" , "66.000-000", 4)\n\n'
        'No exemplo apenas os campos de Bairro e de cep serão alterados no endereço do cliente com ID=4')

        #Busca as informações atuais do Endereco no banco de dados e salva como objeto temp
        temp=Endereco.read(idCliente)

        #Faz as alterações no Obejto temp se os campos não estiverem vazios na função
        #Se os campos estiverem "" não haverá mudanças e os valores permaneceram o mesmo de quando recuperados
        # pelo banco d dados
        if endereco!="":
            temp.endereco=endereco
        if numero!="":
            temp.numero=numero
        if complemento!="":
            temp.complemento=complemento
        if bairro!="":
            temp.bairro=bairro
        if cep!="":
            temp.cep=cep

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar o banco de dados com o Objeto temp utlizando a ID fornecida na função,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Endereco SET endereco=?, numero=?, complemento=?, bairro=?, cep=? WHERE idCliente=?", (temp.endereco,temp.numero,temp.complemento,temp.bairro,temp.cep,idCliente))
            conn.commit()
            return f"Endereco Atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar Endereco no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(id: int) -> str:
        """Utilizado para deletar do banco de dados os dados do Endereco usado ID do cliente selecionado"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)
        #Tenta deletar as informação do endereco do cliente com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Endereco WHERE idCliente=?", (str(id)))
            conn.commit()
            return f"Endereço do cliente: {id} foi deletado com sucesso"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

class Funcionario:
    def __init__(self,id:int,nome:str,funcao:str,login:str,senha:str):
        self.id=id
        self.nome=nome
        self.funcao=funcao
        self.login=login
        self.senha=senha

    def create(nome:str,funcao:str,login:str,senha:str)->str:
        colunas = ("nome", "funcao", "login", "senha")
        valores = (nome, funcao, login, senha)
        response=insert("Funcionario",colunas,valores)
        return response        


    def read(id:str)->object:
        ("Usando a ID de um Funcionario irá retornar os dados do Funcionario")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados do Funcionario no banco de dados usando a ID fornecida, e retorna os dados como obejto 'Funcionario_dados'
        try:
            cursor.execute("SELECT nome,funcao,login,senha FROM Funcionario WHERE idFuncionario=?", (str(id)))
            dados=cursor.fetchone()
            Funcionario_dados=Funcionario(int(id),dados[0],dados[1],dados[2],dados[3])
            return Funcionario_dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar Funcionario no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(id:int,nome:str,funcao:str,login:str,senha:str):
        ("Usado para atualizar um Funcionario no banco de dados.\n\n"
        "Selecione a ID do Funcionario que será atualizado.\n\n"
        'Utilize "" para os campos que não serão alterados e use string para os campos a serem alterados\n\n'
        'EX: Funcionario.update(4,"","Vendedor","","Senha.123")\n\n'
        'No exemplo apenas os campos de Funcao e Senha serão alterados no funcionario com ID=4')

        #Busca as informações atuais do Funcionario no banco de dados e salva como objeto temp
        temp=Funcionario.read(id)

        #Faz as alterações no Obejto temp se os campos não estiverem vazios na função
        #Se os campos estiverem "" não haverá mudanças e os valores permaneceram o mesmo de quando recuperados
        # pelo banco d dados
        
        if nome!="":
            temp.nome=nome
        if funcao!="":
            temp.funcao=funcao
        if login!="":
            temp.login=login
        if senha!="":
            temp.senha=senha

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar o banco de dados com o Objeto temp utlizando a ID fornecida na função,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Funcionario SET nome=?, funcao=?, login=?, senha=? WHERE idFuncionario=?", (temp.nome,temp.funcao,temp.login,temp.senha,id))
            conn.commit()
            return f"Funcionario Atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar Funcionario no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(id: int) -> str:
        """Utilizado para deletar do banco de dados os dados do Funcionario usado ID selecionada"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do Funcionario com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Funcionario WHERE idFuncionario=?", (str(id)))
            conn.commit()
            return f"O Funcionario foi deletado com sucesso"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

    def login(login,senha):
         
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        cursor.execute("Select idFuncionario, nome, funcao  FROM Funcionario WHERE login=? and senha=?",(login,senha))

        return cursor.fetchall()
        
class Servicos:
    def __init__(self,id:int,nome:str,descricao:str,valor:float):
        self.id=id
        self.nome=nome
        self.descricao=descricao
        self.valor=valor

    def create(nome:str,descricao:str,valor:float)->str:
        colunas = ("nome", "descricao", "valor")
        valores = (nome, descricao, valor)
        response=insert("Servicos",colunas,valores)
        return response
    
    def read(id:str)->object:
        ("Usando a ID de um Servico irá retornar os dados do servico como Objeto ")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados do Servico no banco de dados usando a ID fornecida, e retorna os dados como obejto
        try:
            cursor.execute("SELECT nome,descricao,valor FROM Servicos WHERE idServicos=?", (str(id)))
            dados=cursor.fetchone()
            servico_dados=Servicos(id,dados[0],dados[1],dados[2])
            return servico_dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(id:int,nome:str,descricao:str,valor:str):
        ("Usado para atualizar um Servico no banco de dados.\n\n"
        "Selecione a ID do servico que será atualizado.\n\n"
        'Utilize "" para os campos que não serão alterados e use string para os campos a serem alterados\n\n'
        'EX: Servicos.update( "Reparo", "" , "45.21" , 5)\n\n'
        'No exemplo apenas os campos de Tipo e Valor serão alterados no Servico de ID 5 ')

        #Busca as informações atuais do Servico no banco de dados e salva como objeto temp
        temp=Servicos.read(id)

        #Faz as alterações no Obejto temp se os campos não estiverem vazios na função
        #Se os campos estiverem "" não haverá mudanças e os valores permaneceram o mesmo de quando recuperados
        # pelo banco d dados
        if nome!="":
            temp.nome=nome
        if descricao!="":
            temp.descricao=descricao
        if valor!="":
            temp.valor=valor
        

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar o banco de dados com o Objeto temp utlizando a ID fornecida na função,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Servicos SET nome=?, descricao=?, valor=? WHERE idServicos=?", (temp.nome,temp.descricao,temp.valor,id))
            conn.commit()
            return f"Servico Atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar Servico no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(id: int) -> str:
        """Utilizado para deletar do banco de dados os dados do Servico usando a ID selecionada"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do Servico com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Servicos WHERE idServicos=?", (str(id)))
            conn.commit()
            return f"Servico {id}: foi deletado com sucesso"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

class Produto:
    def __init__(self,id:int,nome:str,descricao:str,valor:float):
        self.id=id
        self.nome=nome
        self.descricao=descricao
        self.valor=valor

    def create(nome:str,descricao:str,valor:float):
        colunas = ("nome", "descricao", "valor")
        valores = (nome, descricao, valor)
        response=insert("Produto",colunas,valores)
        return response

    def read(id:str)->object:
        ("Usando a ID de um Produto irá retornar os dados do Produto como Objeto ")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados do Produto no banco de dados usando a ID fornecida, e retorna os dados como obejto
        try:
            cursor.execute("SELECT nome,descricao,valor FROM Produto WHERE idProduto=?", (str(id)))
            dados=cursor.fetchone()
            produto_dados=Produto(id,dados[0],dados[1],dados[2])
            return produto_dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar Produto no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(id:int,nome:str,descricao:str,valor:str):
        ("Usado para atualizar um Produto no banco de dados.\n\n"
        "Selecione a ID do Produto que será atualizado.\n\n"
        'Utilize "" para os campos que não serão alterados e use string para os campos a serem alterados\n\n'
        'EX: Produto.update( "Cadeira", "" , "15.00" , 3)\n\n'
        'No exemplo apenas os campos de Nome e Valor serão alterados no Produto de ID 3 ')

        #Busca as informações atuais do Servico no banco de dados e salva como objeto temp
        temp=Produto.read(id)

        #Faz as alterações no Obejto temp se os campos não estiverem vazios na função
        #Se os campos estiverem "" não haverá mudanças e os valores permaneceram o mesmo de quando recuperados
        # pelo banco d dados
        if nome!="":
            temp.nome=nome
        if descricao!="":
            temp.descricao=descricao
        if valor!="":
            temp.valor=valor
        
        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar o banco de dados com o Objeto temp utlizando a ID fornecida na função,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Produto SET nome=?, descricao=?, valor=? WHERE idProduto=?", (temp.nome,temp.descricao,temp.valor,id))
            conn.commit()
            return f"Produto Atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar Produto no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(id: int) -> str:
        """Utilizado para deletar do banco de dados os dados do Produto usando ID selecionada"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do Produto com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Produto WHERE idProduto=?", (str(id)))
            conn.commit()
            return f"Produto {id}: foi deletado com sucesso"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar Produto \nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

    def listar():
        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados do Produto no banco de dados usando a ID fornecida, e retorna os dados como obejto
        try:
            cursor.execute("SELECT idProduto,nome FROM Produto ORDER BY nome ASC")
            dados=cursor.fetchall()
            return dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar Produto no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

class Carrinho:
    def __init__(self,id:int,idCliente:int,total:float,status:bool):
        self.id=id
        self.idCliente=idCliente
        self.total=total
        self.status=status

    def create(idCliente:int)->str:
        colunas = ("idCliente")
        valores = (f"{idCliente},")
        response=insert("Carrinho",colunas,valores)
        return response

    def read(id:str)->object:
        ("Usando a ID irá retornar os dados de Carrinho como Objeto 'carrinho_dados' ")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados do Carrinho no banco de dados usando a ID fornecida, e retorna os dados como obejto
        try:
            cursor.execute("SELECT idCarrinho,idCliente,total,status FROM carrinho WHERE idCarrinho=?", (str(id)))
            dados=cursor.fetchone()
            carrinho_dados=Carrinho(dados[0],dados[1],dados[2],dados[3])
            return carrinho_dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(id:int,idCliente:int,status:bool):
        ("Usado para atualizar um Carrinho no banco de dados.\n\n"
        "Selecione a ID do carrinho que será atualizado.\n\n"
        'Utilize "" para os campos que não serão alterados e use string para os campos a serem alterados\n\n'
        'EX: Carrinho.update(2, "", 1)\n\n'
        'No exemplo apenas o campo de Status será alterado para TRUE no Carrinho com ID=2'
        "Atributo 'Total' Não é modificado pq ele possui gatilhos de alteração")

        #Busca as informações atuais do Carrinho no banco de dados e salva como objeto temp
        temp=Carrinho.read(id)

        #Faz as alterações no Obejto temp se os campos não estiverem vazios na função
        #Se os campos estiverem "" não haverá mudanças e os valores permaneceram o mesmo de quando recuperados
        # pelo banco d dados
        if idCliente!="":
            temp.idCliente=idCliente
        if status!="":
            temp.status=status

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar o banco de dados com o Objeto temp utlizando a ID fornecida na função,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Carrinho SET idCliente=?, status=? WHERE idCarrinho=?", (temp.idCliente,temp.status,id))
            conn.commit()
            return f"Carrinho atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar o Carrinho no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(id: int) -> str:
        """Utilizado para deletar do banco de dados os dados do Carrinho usando ID selecionada"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do carrinho com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Carrinho WHERE idCarrinho=?", (str(id)))
            conn.commit()
            return f"Carrinho {id} : foi deletado com sucesso"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar Carrinho {id} \nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

class Produto_carrinho:
    def __init__(self,idCarrinho:int,idProduto:int,quantidade:int):
        self.idCarrinho=idCarrinho
        self.idProduto=idProduto
        self.quantidade=quantidade

    def create(idCarrinho:int,idProduto:int,quantidade:int)->str:
        colunas = (idCarrinho, "idProduto", "quantidade")
        valores = (idCarrinho, idProduto, quantidade)
        response=insert("Produto_Carrinho",colunas,valores)
        return response
    def read(idCarrinho:int)->object:
        ("Usando a ID irá retornar os Produtos e quantidade do Carrinho ")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados da tabela Produto_carrinho no banco de dados usando a ID fornecida, e retorna os dados
        try:
            cursor.execute("SELECT * FROM Produto_Carrinho WHERE idCarrinho=?", (str(idCarrinho)))
            dados=cursor.fetchall()
            
            return dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(idCarrinho:int,idProduto:int,quantidade:int):
        ("Usado para modificar a quantidade de um produto em um carrinho")

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar a quantidade de itens no banco de dados utilizando as informações fornecidas,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Produto_Carrinho SET quantidade=? WHERE idCarrinho=? AND idProduto=?", (quantidade,idCarrinho,idProduto))
            conn.commit()
            return f"Carrinho atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar Quantidade de produtos no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(idCarrinho:int,idProduto:int) -> str:
        """Utilizado para deletar do banco de dados o Produto fornecido pela ID de um Carrinho com a ID Fornecida"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do carrinho com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Produto_Carrinho WHERE idCarrinho=? AND idProduto=?", (idCarrinho,idProduto))
            conn.commit()
            return f"Produto {idProduto} foi deletado com sucesso do Carrinho {idCarrinho}"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar Produto {idProduto} do Carrinho {idCarrinho} \nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

class Servico_carrinho:
    def __init__(self,idCarrinho:int,idServico:int,quantidade:int):
        self.idCarrinho=idCarrinho
        self.idServico=idServico
        self.quantidade=quantidade

    def create(idCarrinho:int,idServico:int,quantidade:int)->str:
        colunas = (idCarrinho, "idServico", "quantidade")
        valores = (idCarrinho, idServico, quantidade)
        response=insert("Servico_Carrinho",colunas,valores)
        return response

    def read(idCarrinho:int)->object:
        ("Usando a ID irá retornar os Servicos e quantidade do Carrinho ")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados da tabela Servico_carrinho no banco de dados usando a ID fornecida, e retorna os dados
        try:
            cursor.execute("SELECT * FROM Servico_Carrinho WHERE idCarrinho=?", (str(idCarrinho)))
            dados=cursor.fetchall()
            
            return dados

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar Servicos no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def update(idCarrinho:int,idServico:int,quantidade:int):
        ("Usado para modificar a quantidade de um Servico em um carrinho")

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta atualizar a quantidade de Servicos no banco de dados utilizando as informações fornecidas,
        # retornando a informação se foi bem sucedido
        try:
            cursor.execute("UPDATE Servico_Carrinho SET quantidade=? WHERE idCarrinho=? AND idServicos=?", (quantidade,idCarrinho,idServico))
            conn.commit()
            return f"Carrinho atualizado com sucesso"
        
        # Se houver algum erro será realizado um rollback e informado o erro que orcorreu
        except Exception as e:
            conn.rollback()
            return f"Erro ao atualizar Quantidade de Servicos no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    def delete(idCarrinho:int,idServico:int) -> str:
        """Utilizado para deletar do banco de dados o Servico fornecido pela ID de um Carrinho com a ID Fornecida"""

        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação do carrinho com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Servico_Carrinho WHERE idCarrinho=? AND idServicos=?", (idCarrinho,idServico))
            conn.commit()
            return f"Servico {idServico} foi deletado com sucesso do Carrinho {idCarrinho}"

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar Servico {idServico} do Carrinho {idCarrinho} \nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()

class Venda:
    def __init__(self,id,data,idFuncionario,idCarrinho):
        self.id=id
        self.data=data
        self.idFuncionario=idFuncionario
        self.idCarrinho=idCarrinho

    def create(idFuncionario:int,idCarrinho:int)->str:

        data=datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        colunas = ("data", "idFuncionario", "idCarrinho")
        valores = (data, idFuncionario, idCarrinho)
        response=insert("Venda",colunas,valores)
        return response

    def read(id:int)->object:
        ("Usando a ID da venda irá retornar as informações da venda, podendo usar a ID do carrinho "
        "para procurar os produtos e serviços inseridos nele")

        #Conecta ao banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta ler os dados da vanda no banco de dados usando a ID fornecida, e retorna os dados como objeto
        try:
            cursor.execute("SELECT data,idFuncionario,idCarrinho FROM Venda WHERE idVenda=?", (str(id)))
            dados=cursor.fetchone()
            obj_venda=Venda(id,dados[0],dados[1],dados[2])
            return obj_venda

        #Em caso de erro realiza um rollback por segurança e retorna uma frase com erro
        except Exception as e:
                conn.rollback()
                return f"Erro ao selecionar Servicos no banco de dados\nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dados
        finally:
            conn.close()

    #Por sergurança não haverá função update. Upadte de uma venda mudará os itens no carrinho.
    #Então convem deixar as informações de quem vendeu, e quando vendeu e qual carrinho associado.

    def delete(id:int) -> str:
        ("""Utilizado para deletar do banco de dados os dados de uma venda realizada. 
        Realizar somente para deletar uma compra ja efetuada""")
        
        #Inicia conexão com o banco de dados
        conn = sqlite3.connect(db.db_filename)
        cursor = conn.cursor()
        cursor.execute(db.password)

        #Tenta deletar as informação da Venda com a ID fornecida e retornando str de sucesso
        try:
            cursor.execute("DELETE FROM Venda WHERE idVenda=?", (id,))
            conn.commit()
            return f"Venda {id} foi deletado com sucesso "

        #Em caso de falha um rollback será realizado e uma str informa que ocorreu um erro e qual o erro                
        except Exception as e:
                conn.rollback()
                return f"Erro ao Deletar Venda {id} no Banco de dados \nErro: {e}"

        #Finaliza com o encerramento da conexão com o banco de dadosa
        finally:
            conn.close()
            
