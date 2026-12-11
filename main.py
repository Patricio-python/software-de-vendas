from PyQt5 import uic,QtWidgets
from datetime import datetime
import database.database as db, database.classe as cls

global funcionario_id,funcionario_nome,funcionario_funcao,idCliente_att,idProduto_att
#Variaveis para funcionario

funcionario_id=0
funcionario_nome=""
funcionario_funcao=""
#Variaveis para clientes
idCliente_att=0

idProduto_att=0

def test_starter():
    #Criado somente para evitar ter que colocar login sempre que for testar o programa
    #Será removido após finalização o programa
    funcionario_id=1
    funcionario_nome="Teste"
    funcionario_funcao="Administrador"
    tela_main.hud.setCurrentIndex(0)
    tela_main.boas_vindas_txt.setText(f'Bem-vindo!\n\n{funcionario_nome}\n{funcionario_funcao}\n\nData: {(datetime.now().strftime("%d/%m/%Y %H:%M"))}')
    tela_main.show()

#Função para login
def entrar():
    #Set das variáveis
    login=tela_login.txt_login.text()
    senha=tela_login.txt_senha.text()

    #Função para buscar as informações do banco de dados
    fetch=cls.Funcionario.login(login,senha)
    
    if fetch:
        #Guardando os dados do funcionario para uso futuro
        funcionario_id=fetch[0][0]
        funcionario_nome=fetch[0][1]
        funcionario_funcao=fetch[0][2]

        #Set para as boas vindas e mostrar data atual
        tela_main.hud.setCurrentIndex(0)
        tela_main.boas_vindas_txt.setText(f'Bem-vindo!\n\n{funcionario_nome}\n{funcionario_funcao}\n\nData: {(datetime.now().strftime("%d/%m/%Y %H:%M"))}')

        #Fecha a tela de login e abre a tela principal
        tela_login.close()
        tela_main.show()

    else:
        #Se não corresponder as credenciais uma tela irá alertar que o acesso está negado
        QtWidgets.QMessageBox.warning(tela_login, "Atenção", "Acesso negado")

def popular_tabela(tabela_widget, dados):
    """Função auxiliar para evitar repetir loops de preenchimento de tabela."""
    if isinstance(dados, str):  # Caso o fsql retorne uma mensagem de erro
        print(dados)
        return

    tabela_widget.setRowCount(len(dados))
    for i, linha in enumerate(dados):
        for j, campo in enumerate(linha):
           tabela_widget.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

#Funções para navegação no programa
class Nav:
    def __init__(self):
        pass

    def aba_venda():
        Venda.listar_servico()
        Venda.listar_produto()
        tela_main.buscar_venda_servico_txt.clear()
        tela_main.buscar_venda_produto_txt.clear()
        tela_main.venda_cpf.clear()
        tela_main.hud.setCurrentIndex(1)

    def aba_clientes():
        tela_main.buscar_cliente_txt.clear()
        Cliente.filtrar()
        tela_main.hud.setCurrentIndex(2)

    def aba_produtos():
        tela_main.buscar_produto_txt.clear()
        Produto.filtrar() #Lista Produtos do banco de dados na tabela
        Produto.clear() #Limpa as informações que possam ter ficados por uso anterior
        tela_main.hud.setCurrentIndex(6) #Troca a aba atual para a aba de Produtos

    def aba_servicos():
        tela_main.buscar_servico_txt.clear()
        tela_main.hud.setCurrentIndex(4)
        Servico.filtrar()
        Servico.clear()

#Funções para administração de clientes
class Cliente:
    def __init__(self):
        pass
    
    def filtrar():
        termo = tela_main.buscar_cliente_txt.text().strip()
        
        # Se estiver vazio, lista todos; se tiver texto, filtra
        if termo == "":
            dados = cls.Cliente.listar()
        else:
            dados = cls.Cliente.buscar(termo)
            
        popular_tabela(tela_main.tabela_clientes, dados)
    
    def cadastro():
        #Seta a variavel para fazer o cadastro de cientes
        global administracao_cliente
        administracao_cliente=int(1)

        tela_main.cliente_cad_label.setText("Cadastro do Cliente")
        #Muda os placeholders para mostrar ao cliente o que mudar
        tela_main.nome_cliente_txt.setPlaceholderText("Nome")
        tela_main.sobrenome_cliente_txt.setPlaceholderText("sobrenome")
        tela_main.cpf_cliente_txt.setPlaceholderText("CPF (Ex: 000.000.000-00)")
        tela_main.telefone_cliente_txt.setPlaceholderText("Telefone (Ex: (91) 99999-9999)")
                                    
        #Muda os placeholders para endereco
        tela_main.logradouro_endereco_txt.setPlaceholderText("Logradouro (Rua, Avenida, Travessa...)")
        tela_main.numero_endereco_txt.setPlaceholderText("Numero")
        tela_main.complemento_endereco_txt.setPlaceholderText("Complemento (Apto, Bloco, Casa...)")
        tela_main.bairro_endereco_txt.setPlaceholderText("Bairro")
        tela_main.cep_endereco_txt.setPlaceholderText("CEP")
        
        #Leva a aba de cadastro
        tela_main.hud.setCurrentIndex(3)

    def atualizar():
        global administracao_cliente,idCliente_att
        administracao_cliente=2

        tela_main.cliente_cad_label.setText("Altere o que estiver diferente")
        linha = tela_main.tabela_clientes.currentRow()
        if linha==-1:
            QtWidgets.QMessageBox.warning(tela_main, "Atualização de Cliente", f"<span style='color: #333;'>Selecione um cliente para poder prosseguir</span>")
        else:
            
            idCliente_att= tela_main.tabela_clientes.item(linha, 0).text()
            
            cliente_temp=cls.Cliente.read(idCliente_att)
            endereco_temp=cls.Endereco.read(idCliente_att)
            
            #Muda os placeholders para mostrar ao cliente o que mudar
            tela_main.nome_cliente_txt.setPlaceholderText(cliente_temp.nome)
            tela_main.sobrenome_cliente_txt.setPlaceholderText(cliente_temp.sobrenome)
            tela_main.cpf_cliente_txt.setPlaceholderText(f'{cliente_temp.cpf[:3]}.***.***-{cliente_temp.cpf[-2:]}')
            tela_main.telefone_cliente_txt.setPlaceholderText(cliente_temp.telefone)
                                    
            #Muda os placeholders para endereco
            tela_main.logradouro_endereco_txt.setPlaceholderText(endereco_temp.endereco)
            tela_main.numero_endereco_txt.setPlaceholderText(endereco_temp.numero)
            tela_main.complemento_endereco_txt.setPlaceholderText(endereco_temp.complemento)
            tela_main.bairro_endereco_txt.setPlaceholderText(endereco_temp.bairro)
            tela_main.cep_endereco_txt.setPlaceholderText(endereco_temp.cep)

            tela_main.hud.setCurrentIndex(3)

    def imprimir():
        pass

    def salvar():
        if administracao_cliente==int(1):

            #Informações do Cliente
            nome=tela_main.nome_cliente_txt.text()
            sobrenome=tela_main.sobrenome_cliente_txt.text()
            cpf=tela_main.cpf_cliente_txt.text()
            telefone=tela_main.telefone_cliente_txt.text()
            
            #Informações do endereço
            logradouro=tela_main.logradouro_endereco_txt.text()
            numero=tela_main.numero_endereco_txt.text()
            complemento=tela_main.complemento_endereco_txt.text()
            bairro=tela_main.bairro_endereco_txt.text()
            cep=tela_main.cep_endereco_txt.text()

            if nome=='' or sobrenome=='' or cpf=='' or telefone=='' or logradouro=='' or numero=='' or bairro=='' or cep=='':
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>Complete todos os campos para prosseguir</span>")

            else:
                #Check para analizar se o cpf esta cadastrado
                check=cls.Cliente.cpf_Check(cpf)

                #Se der positivo retorna a mensagem que o cpf ja esta cadastrado
                if check:
                    QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>CPF já cadastrado no sistema!</span>")
                
                #ao contrario o cadastro continua
                else:
                    try:
                        cls.Cliente.create(nome,sobrenome,cpf,telefone) #Cadastra os dados do cliente
                        id_cliente=cls.Cliente.lastrow() #Recupera a ID do cliente criado para usar para criar o endereço
                        cls.Endereco.create(logradouro,numero,complemento,bairro,cep,id_cliente[0][0]) #Cria o endereço vinculando com a ID do cliente

                        QtWidgets.QMessageBox.information(tela_main, "Cadastro de cliente", "<span style='color: #333;'>Cliente cadastrado com sucesso</span>")

                        Cliente.filtrar() #Atualiza a lista de clientes
                        Cliente.voltar() #Retorna a pagina de clientes inicial

                    #Se algum erro ocorrer, um alerta irá aparecer na tela 
                    except Exception as e:
                        QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>Houve um problema ao cadastrar o cliente\nErro:{e}</span>")
                    
                Cliente.clear()

        elif administracao_cliente==int(2):
            #Informações do Cliente
            nome=tela_main.nome_cliente_txt.text()
            sobrenome=tela_main.sobrenome_cliente_txt.text()
            cpf=tela_main.cpf_cliente_txt.text()
            telefone=tela_main.telefone_cliente_txt.text()
            
            #Informações do endereço
            logradouro=tela_main.logradouro_endereco_txt.text()
            numero=tela_main.numero_endereco_txt.text()
            complemento=tela_main.complemento_endereco_txt.text()
            bairro=tela_main.bairro_endereco_txt.text()
            cep=tela_main.cep_endereco_txt.text()

            try:
                cls.Cliente.update(idCliente_att,nome,sobrenome,cpf,telefone)
                cls.Endereco.update(logradouro,numero,complemento,bairro,cep,idCliente_att)
                QtWidgets.QMessageBox.information(tela_main, "Atualização de cliente", "<span style='color: #333;'>Cliente atualizado com sucesso</span>")

            except Exception as e:
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>Erro ao atualizar\nERRO: {e}</span>")

            finally:
                Cliente.clear()
                Cliente.filtrar()
                Cliente.voltar()
        else:
            QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>ERRO: {e}</span>")

    def clear():
        #Limpa informações do cliente antigo se existir
        tela_main.nome_cliente_txt.clear()
        tela_main.sobrenome_cliente_txt.clear()
        tela_main.cpf_cliente_txt.clear()
        tela_main.telefone_cliente_txt.clear()
                        
        #Limpa Informações do endereço se existir
        tela_main.logradouro_endereco_txt.clear()
        tela_main.numero_endereco_txt.clear()
        tela_main.complemento_endereco_txt.clear()
        tela_main.bairro_endereco_txt.clear()
        tela_main.cep_endereco_txt.clear()

    def voltar():
        global administracao_cliente
        administracao_cliente=0
        Cliente.clear()
        tela_main.hud.setCurrentIndex(2)

#Funções para administração de Produtos
class Produto:
    def __init__(self):
        pass

    def filtrar():
        termo = tela_main.buscar_produto_txt.text().strip()
        
        # Se estiver vazio, lista todos; se tiver texto, filtra
        if termo == "":
            dados = cls.Produto.listar()
        else:
            dados = cls.Produto.buscar(termo)
            
        popular_tabela(tela_main.produto_tabela, dados)
 
    #Funções para adiministração de produtos
    def clear():
        #Atribuição de informações base a aba produto
        tela_main.produto_nome_label.setText("Nome do Produto")
        tela_main.produto_descricao_plainTxt.setPlainText("Descrição do Produto")
        tela_main.produto_valor_label.setText("00.00")    

    def clear_cadastro():
        #Atribuição de informações base a aba produto
        tela_main.produto_nome_txt.setText("")
        tela_main.produto_descricao_txt.setPlainText("")
        tela_main.produto_valor_txt.setText("")    

    def listar():
        dados=cls.Produto.listar()
        tela_main.produto_tabela.setRowCount(len(dados))
        for i, prod in enumerate(dados):
            for j, campo in enumerate(prod):
                tela_main.produto_tabela.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

    def descricao():
        #Seleção da linha
        linha = tela_main.produto_tabela.currentRow()
        
        #Seleção se uma linha for selecionada
        if linha>=0:
            #Identifica a ID do produto
            id_produto= tela_main.produto_tabela.item(linha, 0).text() 
            #Cria o objeto Produto usando a ID selecionada
            produto=cls.Produto.read(id_produto)

            #Atribui as informações na Tela
            tela_main.produto_nome_label.setText(produto.nome)
            tela_main.produto_descricao_plainTxt.setPlainText(produto.descricao)
            valor=f'{produto.valor:.2f}'
            tela_main.produto_valor_label.setText(valor)
 
    def cadastrar():

        #Seta a variavel para fazer o cadastro de cientes
        global administracao_Produto
        administracao_Produto=int(1)

        tela_main.cliente_cad_label.setText("Cadastro do Produto")
        #Muda os placeholders para mostrar ao cliente o que mudar
        tela_main.produto_nome_txt.setPlaceholderText("Nome do Produto")
        tela_main.produto_valor_txt.setPlaceholderText("Valor R$ (Ex: 35,00)")
        tela_main.produto_descricao_txt.setPlaceholderText("Descrição detalhada do produto...")

        Produto.clear_cadastro()
        #Leva a aba de cadastro
        tela_main.hud.setCurrentIndex(7)
 
    def alterar():
        global administracao_Produto,idProduto_att
        administracao_Produto=2
        Produto.clear_cadastro()
        tela_main.cadastro_produto_label.setText("Altere o que estiver diferente")
        linha = tela_main.produto_tabela.currentRow()
        if linha==-1:
            QtWidgets.QMessageBox.warning(tela_main, "Atualização de Produto", f"<span style='color: #333;'>Selecione um produto para poder prosseguir</span>")
        else:
            
            idProduto_att= tela_main.produto_tabela.item(linha, 0).text()
            
            produto_temp=cls.Produto.read(idProduto_att)
                        
            #Muda os placeholders para mostrar ao cliente o que mudar
            tela_main.produto_nome_txt.setPlaceholderText(produto_temp.nome)
            tela_main.produto_valor_txt.setPlaceholderText(f'{produto_temp.valor}')
            tela_main.produto_descricao_txt.setPlaceholderText(produto_temp.descricao)

            tela_main.hud.setCurrentIndex(7)

    def salvar():
        if administracao_Produto==int(1):

            #Informações do Produto
            nome=tela_main.produto_nome_txt.text().strip()
            descricao=tela_main.produto_descricao_txt.toPlainText().strip()
            try:
                valor=float(tela_main.produto_valor_txt.text().replace(",",".").strip())
            except:                            
                valor="erro"            
        
            if nome=='' or valor=='' or descricao=='':
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de produto", f"<span style='color: #333;'>Complete todos os campos para prosseguir</span>")
            elif not isinstance(valor,float):
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de produto", f"<span style='color: #333;'>Valor inválido!\nUse valores inteiros EX: 20.00</span>")
            else:
                try:
                    cls.Produto.create(nome,descricao,valor) #Cadastra os dados do cliente
                    
                    QtWidgets.QMessageBox.information(tela_main, "Cadastro de Produto", "<span style='color: #333;'>Produto cadastrado com sucesso</span>")

                #Se algum erro ocorrer, um alerta irá aparecer na tela 
                except Exception as e:
                    QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Produto", f"<span style='color: #333;'>Houve um problema ao cadastrar o Produto\nErro:{e}</span>")

            Produto.clear()
            Produto.filtrar()

        elif administracao_Produto==int(2):
            
            #Informações do Produto
            nome=tela_main.produto_nome_txt.text().strip()
            valor=tela_main.produto_valor_txt.text().replace(",",".").strip()
            descricao=tela_main.produto_descricao_txt.toPlainText().strip()
        
            if valor!="":        
                try:
                    valor=float(tela_main.produto_valor_txt.text().replace(",",".").strip())
                except:                            
                    valor="erro"            
            
            if not isinstance(valor,float) and valor!="":
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de produto", f"<span style='color: #333;'>Valor inválido!\nUse valores inteiros EX: 20.00</span>")
            
            else:
                try:
                    cls.Produto.update(idProduto_att,nome,descricao,valor)

                    QtWidgets.QMessageBox.information(tela_main, "Atualização de Poduto", "<span style='color: #333;'>Produto atualizado com sucesso</span>")

                except Exception as e:
                    QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Produto", f"<span style='color: #333;'>Erro ao atualizar\nERRO: {e}</span>")

                finally:
                    Produto.clear()
                    Produto.filtrar()
                    Produto.voltar()
        else:
            QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Produto", f"<span style='color: #333;'>ERRO: {e}</span>")

    def voltar():
        global administracao_Produto
        administracao_Produto=0
        Produto.clear()
        tela_main.hud.setCurrentIndex(6)

#Funções para administração de Serviços
class Servico:
    def __init__(self):
        pass

    def filtrar():
        termo = tela_main.buscar_servico_txt.text().strip()
        
        # Se estiver vazio, lista todos; se tiver texto, filtra
        if termo == "":
            dados = cls.Servicos.listar()
        else:
            dados = cls.Servicos.buscar(termo)
            
        popular_tabela(tela_main.servico_tabela, dados)

    #Funções para adiministração de Servico
    def clear():
        #Atribuição de informações base a aba Serviço
        tela_main.servico_nome_label.setText("Nome do Serviço")
        tela_main.servico_descricao_txt.setPlainText("Descrição do Serviço")
        tela_main.servico_valor_label.setText("00.00")    

    def clear_cadastro():
        #Atribuição de informações base a aba Serviço
        tela_main.servico_nome_label.setText("")
        tela_main.servico_descricao_txt.setPlainText("")
        tela_main.servico_valor_label.setText("")   

    def listar():
        dados=cls.Servicos.listar()
        tela_main.servico_tabela.setRowCount(len(dados))
        for i, serv in enumerate(dados):
            for j, campo in enumerate(serv):
                tela_main.servico_tabela.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

    def descricao():
        #Seleção da linha
        linha = tela_main.servico_tabela.currentRow()
        
        #Seleção se uma linha for selecionada
        if linha>=0:
            #Identifica a ID do Serviço
            id_servico= tela_main.servico_tabela.item(linha, 0).text() 
            #Cria o objeto Serviço usando a ID selecionada
            servico=cls.Servicos.read(id_servico)

            #Atribui as informações na Tela
            tela_main.servico_nome_label.setText(servico.nome)
            tela_main.servico_descricao_txt.setPlainText(servico.descricao)
            valor=f'{servico.valor:.2f}'
            tela_main.servico_valor_label.setText(valor)
 
    def cadastrar():

        #Seta a variavel para fazer o cadastro de Serviços
        global administracao_servico
        administracao_servico=int(1)

        tela_main.servico_cad_label.setText("Cadastro do Serviço")
        #Muda os placeholders para mostrar ao funcionario o que mudar
        tela_main.servico_cad_nome_txt.setPlaceholderText("Nome do Serviço")
        tela_main.servico_cad_valor_txt.setPlaceholderText("Valor R$ (Ex: 35,00)")
        tela_main.servico_cad_desc_txt.setPlaceholderText("Descrição detalhada do Serviço...")

        Servico.clear_cadastro()
        #Leva a aba de cadastro
        tela_main.hud.setCurrentIndex(5)
 
    def alterar():
        global administracao_servico,idServico_att
        administracao_servico=2
        
        Servico.clear_cadastro()
        tela_main.servico_cad_label.setText("Altere o que estiver diferente")
        linha = tela_main.servico_tabela.currentRow()
        if linha==-1:
            QtWidgets.QMessageBox.warning(tela_main, "Atualização de Serviço", f"<span style='color: #333;'>Selecione um Serviço para poder prosseguir</span>")
        else:
            
            idServico_att= tela_main.servico_tabela.item(linha, 0).text()
            
            servico_temp=cls.Servicos.read(idServico_att)
                        
            #Muda os placeholders para mostrar ao cliente o que mudar
            tela_main.servico_cad_nome_txt.setPlaceholderText(servico_temp.nome)
            tela_main.servico_cad_valor_txt.setPlaceholderText(f'{servico_temp.valor}')
            tela_main.servico_cad_desc_txt.setPlaceholderText(servico_temp.descricao)

            tela_main.hud.setCurrentIndex(5)

    def salvar():
        if administracao_servico==int(1):

            #Informações do Serviço
            nome=tela_main.servico_cad_nome_txt.text().strip()
            descricao=tela_main.servico_cad_desc_txt.toPlainText().strip()
            try:
                valor=float(tela_main.servico_cad_valor_txt.text().replace(",",".").strip())
            except:                            
                valor="erro"            
        
            if nome=='' or valor=='' or descricao=='':
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Serviço", f"<span style='color: #333;'>Complete todos os campos para prosseguir</span>")
            
            elif not isinstance(valor,float):
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Serviço", f"<span style='color: #333;'>Valor inválido!\nUse valores inteiros EX: 20.00</span>")
            
            else:
                try:
                    cls.Servicos.create(nome,descricao,valor) #Cadastra os dados do cliente
                    
                    QtWidgets.QMessageBox.information(tela_main, "Cadastro de Serviço", "<span style='color: #333;'>Serviço cadastrado com sucesso</span>")

                #Se algum erro ocorrer, um alerta irá aparecer na tela 
                except Exception as e:
                    QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Serviço", f"<span style='color: #333;'>Houve um problema ao cadastrar o Serviço\nErro:{e}</span>")

            Servico.clear()
            Servico.filtrar()

        elif administracao_servico==int(2):
            
            #Informações do Serviço
            nome=tela_main.servico_cad_nome_txt.text().strip()
            valor_temp=tela_main.servico_cad_valor_txt.text().replace(",",".").strip()
            descricao=tela_main.servico_cad_desc_txt.toPlainText().strip()
        
            if valor_temp!="":        
                try:
                    valor=float(valor_temp)
                except:                            
                    valor="erro"            
            
            if not isinstance(valor,float) and valor_temp!="":
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Serviço", f"<span style='color: #333;'>Valor inválido!\nUse valores inteiros EX: 20.00</span>")
            
            else:
                try:
                    cls.Servicos.update(idServico_att,nome,descricao,valor)

                    QtWidgets.QMessageBox.information(tela_main, "Atualização de Serviço", "<span style='color: #333;'>Serviço atualizado com sucesso</span>")

                except Exception as e:
                    QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Serviço", f"<span style='color: #333;'>Erro ao atualizar\nERRO: {e}</span>")

                finally:
                    Servico.clear()
                    Servico.filtrar()
                    Servico.voltar()
        else:
            QtWidgets.QMessageBox.warning(tela_main, "Cadastro de Serviço", f"<span style='color: #333;'>ERRO: {e}</span>")

    def voltar():
        global administracao_servico
        administracao_servico=0
        Servico.clear()
        tela_main.hud.setCurrentIndex(4)

class Venda:
    def __init__(self):
        pass
    
    def listar_servico():
        dados=cls.Servicos.listar()
        tela_main.venda_servico_tabela.setRowCount(len(dados))
        for i, serv in enumerate(dados):
            for j, campo in enumerate(serv):
                tela_main.venda_servico_tabela.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

    def filtrar_servico():
        termo = tela_main.buscar_venda_servico_txt.text().strip()
        
        # Se estiver vazio, lista todos; se tiver texto, filtra
        if termo == "":
            dados = cls.Servicos.listar()
        else:
            dados = cls.Servicos.buscar(termo)
            
        popular_tabela(tela_main.venda_servico_tabela, dados)

    def listar_produto():
        dados=cls.Produto.listar()
        tela_main.venda_produto_tabela.setRowCount(len(dados))
        for i, serv in enumerate(dados):
            for j, campo in enumerate(serv):
                tela_main.venda_produto_tabela.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

    def filtrar_produto():
        termo = tela_main.buscar_venda_produto_txt.text().strip()
        
        # Se estiver vazio, lista todos; se tiver texto, filtra
        if termo == "":
            dados = cls.Produto.listar()
        else:
            dados = cls.Produto.buscar(termo)
            
        popular_tabela(tela_main.venda_produto_tabela, dados)
#########################################################
log = QtWidgets.QApplication([])

#Telas
#Configuração de telas
tela_login = uic.loadUi("ui/login.ui")          #Tela de login
tela_main = uic.loadUi("ui/sistema_loja.ui")    #Tela principal do programa

#Configuração de botões
    #Configruação de botões de login
bt_login=tela_login.btn_entrar.clicked.connect(entrar)

    #Configurações de botões da tela principal
        
        #Configuração dos botões de navegação

bt_venda=tela_main.btn_venda.clicked.connect(Nav.aba_venda)
bt_clientes=tela_main.btn_clientes.clicked.connect(Nav.aba_clientes)
bt_produtos=tela_main.btn_produtos.clicked.connect(Nav.aba_produtos)
bt_servicos=tela_main.btn_servicos.clicked.connect(Nav.aba_servicos)
        
        #Configuração dos botões da aba Clientes
btn_cadastrar_cliente=tela_main.btn_cliente_cadastrar.clicked.connect(Cliente.cadastro)
btn_alterar_cliente=tela_main.btn_cliente_alterar.clicked.connect(Cliente.atualizar)
btn_imprimir_cliente=tela_main.btn_cliente_imprimir.clicked.connect(Cliente.imprimir)
        #Configuração dos botões da aba cadastro de Clientes
btn_imprimir_cliente=tela_main.btn_cliente_cadastro_voltar.clicked.connect(Cliente.voltar)
btn_imprimir_cliente=tela_main.btn_cliente_cadastro_salvar.clicked.connect(Cliente.salvar)

tela_main.buscar_cliente_txt.textChanged.connect(Cliente.filtrar)
tela_main.buscar_servico_txt.textChanged.connect(Servico.filtrar)
tela_main.buscar_produto_txt.textChanged.connect(Produto.filtrar)
tela_main.buscar_venda_servico_txt.textChanged.connect(Venda.filtrar_servico)
tela_main.buscar_venda_produto_txt.textChanged.connect(Venda.filtrar_produto)

        #Configuração dos botões da aba Produtos
btn_cadastrar_produto=tela_main.produto_cadastro_btn.clicked.connect(Produto.cadastrar)
btn_alterar_produto=tela_main.produto_atualizar_btn.clicked.connect(Produto.alterar)
btn_salvar_produto=tela_main.produto_salvar_btn.clicked.connect(Produto.salvar)
btn_voltar_produto=tela_main.produto_voltar_btn.clicked.connect(Produto.voltar)

    #Configuração de tabelas
        #Tabelas de Produtos
tela_main.produto_tabela.cellClicked.connect(Produto.descricao)

        #Configuração dos botões da aba Servicos
btn_cadastrar_produto=tela_main.servico_cadastro_bt.clicked.connect(Servico.cadastrar)
btn_alterar_produto=tela_main.servico_atualizar_bt.clicked.connect(Servico.alterar)
btn_salvar_produto=tela_main.servico_salvar_btn.clicked.connect(Servico.salvar)
btn_voltar_produto=tela_main.servico_voltar_btn.clicked.connect(Servico.voltar)

    #Configuração de tabelas
        #Tabelas de Servico
tela_main.servico_tabela.cellClicked.connect(Servico.descricao)

if __name__ == "__main__":
    test_starter()
    #tela_main.show()
    log.exec()
