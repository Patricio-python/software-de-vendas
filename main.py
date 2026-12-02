from PyQt5 import uic,QtWidgets
import database as db, objeto as obj
from datetime import datetime

global funcionario_id,funcionario_nome,funcionario_funcao,administracao_cliente
#Variaveis para funcionario
funcionario_id=0
funcionario_nome=""
funcionario_funcao=""
#Variaveis para cadastro
administracao_cliente=int()
#Variaveis para clientes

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
    tela_main.hud.setCurrentIndex(6)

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


#Funções de navegações
def aba_cliente_cadastro():
    #Seta a variavel para fazer o cadastro de cientes
    global administracao_cliente
    administracao_cliente=int(1)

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

    #Leva a aba de cadastro
    tela_main.hud.setCurrentIndex(3)

def aba_cliente_Atualizar():
    administracao_cliente=2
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
    else:
        pass
def cliente_voltar():
    administracao_cliente=0
    tela_main.hud.setCurrentIndex(2)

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

if __name__ == "__main__":
    test_starter()
    #tela_main.show()
    log.exec()
