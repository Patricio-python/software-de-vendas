from PyQt5 import uic,QtWidgets
import database as db, objeto as obj
from datetime import datetime

global funcionario_id,funcionario_nome,funcionario_funcao,idCliente_att
#Variaveis para funcionario
funcionario_id=0
funcionario_nome=""
funcionario_funcao=""
#Variaveis para clientes
idCliente_att=0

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
    fetch=obj.Funcionario.login(login,senha)
    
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

#Funções para navegação no programa
def aba_venda():
    tela_main.hud.setCurrentIndex(1)

def aba_clientes():
    cliente_listar()
    tela_main.hud.setCurrentIndex(2)

def aba_produtos():
    listar_produto() #Lista Produtos do banco de dados na tabela
    clear_produtos() #Limpa as informações que possam ter ficados por uso anterior
    tela_main.hud.setCurrentIndex(6) #Troca a aba atual para a aba de Produtos

def clear_produtos():
        #Atribuição de informações base a aba produto
        tela_main.produto_nome_label.setText("Nome do Produto")
        tela_main.produto_descricao_txt.setPlainText("Descrição do Produto")
        tela_main.produto_valor_label.setText("00.00")    
def aba_servicos():
    tela_main.hud.setCurrentIndex(4)

#Funções para administração de clientes
    #cria a lista de clientes na aba
def cliente_listar():
    dados=obj.Cliente.listar()
    tela_main.tabela_clientes.setRowCount(len(dados))
    for i, cli in enumerate(dados):
        for j, campo in enumerate(cli):
            tela_main.tabela_clientes.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

def cliente_clear():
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

    #Funções de navegações

def aba_cliente_cadastro():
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

def aba_cliente_Atualizar():
    global administracao_cliente,idCliente_att
    administracao_cliente=2

    tela_main.cliente_cad_label.setText("Altere o que estiver diferente")
    linha = tela_main.tabela_clientes.currentRow()
    if linha==-1:
        QtWidgets.QMessageBox.warning(tela_main, "Atualização de Cliente", f"<span style='color: #333;'>Selecione um cliente para poder prosseguir</span>")
    else:
        
        idCliente_att= tela_main.tabela_clientes.item(linha, 0).text()
        
        cliente_temp=obj.Cliente.read(idCliente_att)
        endereco_temp=obj.Endereco.read(idCliente_att)
        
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

def cliente_imprimir():
    pass

def cliente_salvar():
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
            check=obj.Cliente.cpf_Check(cpf)

            #Se der positivo retorna a mensagem que o cpf ja esta cadastrado
            if check:
                QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>CPF já cadastrado no sistema!</span>")
            
            #ao contrario o cadastro continua
            else:
                try:
                    obj.Cliente.create(nome,sobrenome,cpf,telefone) #Cadastra os dados do cliente
                    id_cliente=obj.Cliente.lastrow() #Recupera a ID do cliente criado para usar para criar o endereço
                    obj.Endereco.create(logradouro,numero,complemento,bairro,cep,id_cliente[0][0]) #Cria o endereço vinculando com a ID do cliente

                    QtWidgets.QMessageBox.information(tela_main, "Cadastro de cliente", "<span style='color: #333;'>Cliente cadastrado com sucesso</span>")

                    cliente_listar() #Atualiza a lista de clientes
                    cliente_voltar() #Retorna a pagina de clientes inicial

                #Se algum erro ocorrer, um alerta irá aparecer na tela 
                except Exception as e:
                    QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>Houve um problema ao cadastrar o cliente\nErro:{e}</span>")
                
            cliente_clear()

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
            obj.Cliente.update(idCliente_att,nome,sobrenome,cpf,telefone)
            obj.Endereco.update(logradouro,numero,complemento,bairro,cep,idCliente_att)
            QtWidgets.QMessageBox.information(tela_main, "Atualização de cliente", "<span style='color: #333;'>Cliente atualizado com sucesso</span>")

        except Exception as e:
            QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>Erro ao atualizar\nERRO: {e}</span>")

        finally:
            cliente_clear()
            cliente_listar()
            cliente_voltar()
    else:
        QtWidgets.QMessageBox.warning(tela_main, "Cadastro de cliente", f"<span style='color: #333;'>ERRO: {e}</span>")

def cliente_voltar():
    administracao_cliente=0
    cliente_clear()
    tela_main.hud.setCurrentIndex(2)

#Funções para adiministração de produtos
def listar_produto():
    dados=obj.Produto.listar()
    tela_main.produto_tabela.setRowCount(len(dados))
    for i, prod in enumerate(dados):
        for j, campo in enumerate(prod):
            tela_main.produto_tabela.setItem(i, j, QtWidgets.QTableWidgetItem(str(campo)))

def descricao_produto():
    #Seleção da linha
    linha = tela_main.produto_tabela.currentRow()
    
    #Seleção se uma linha for selecionada
    if linha>=0:
        #Identifica a ID do produto
        id_produto= tela_main.produto_tabela.item(linha, 0).text() 
        #Cria o objeto Produto usando a ID selecionada
        produto=obj.Produto.read(id_produto)

        #Atribui as informações na Tela
        tela_main.produto_nome_label.setText(produto.nome)
        tela_main.produto_descricao_txt.setPlainText(produto.descricao)
        tela_main.produto_valor_label.setText((f'{produto.valor:.2f}'))
        
def cadastrar_produto():
    pass 
def alterar_produto():
    pass
def salvar_produto():
    pass
def voltar_produto():
    pass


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

bt_venda=tela_main.btn_venda.clicked.connect(aba_venda)
bt_clientes=tela_main.btn_clientes.clicked.connect(aba_clientes)
bt_produtos=tela_main.btn_produtos.clicked.connect(aba_produtos)
bt_servicos=tela_main.btn_servicos.clicked.connect(aba_servicos)
        
        #Configuração dos botões da aba Clientes
btn_cadastrar_cliente=tela_main.btn_cliente_cadastrar.clicked.connect(aba_cliente_cadastro)
btn_alterar_cliente=tela_main.btn_cliente_alterar.clicked.connect(aba_cliente_Atualizar)
btn_imprimir_cliente=tela_main.btn_cliente_imprimir.clicked.connect(cliente_imprimir)
        #Configuração dos botões da aba cadastro de Clientes
btn_imprimir_cliente=tela_main.btn_cliente_cadastro_voltar.clicked.connect(cliente_voltar)
btn_imprimir_cliente=tela_main.btn_cliente_cadastro_salvar.clicked.connect(cliente_salvar)


        #Configuração dos botões da aba Produtos
btn_cadastrar_produto=tela_main.produto_cadastro_btn.clicked.connect(cadastrar_produto)
btn_alterar_produto=tela_main.produto_atualizar_btn.clicked.connect(alterar_produto)
btn_salvar_produto=tela_main.produto_salvar_btn.clicked.connect(salvar_produto)
btn_voltar_produto=tela_main.produto_voltar_btn.clicked.connect(voltar_produto)

    #Configuração de tabelas
        #Tabelas de Produtos
tela_main.produto_tabela.cellClicked.connect(descricao_produto)
if __name__ == "__main__":
    test_starter()
    #tela_main.show()
    log.exec()
