from PyQt5 import uic,QtWidgets
import database as db, objeto as obj

global funcionario_id,funcionario_nome,funcionario_funcao
funcionario_id=0
funcionario_nome=""
funcionario_funcao=""

def entrar():
    login=tela_login.txt_login.text()
    senha=tela_login.txt_senha.text()
    
    fetch=obj.Funcionario.login(login,senha)
    
    if fetch:

        funcionario_id=fetch[0][0]
        funcionario_nome=fetch[0][1]
        funcionario_funcao=fetch[0][2]
        
        tela_login.close()
        #ajustar a aba que irá abrir, e aba de boas vindas
        tela_main.show()
    else:
        QtWidgets.QMessageBox.warning(tela_login, "Atenção", "Acesso negado")

log = QtWidgets.QApplication([])


#Configuração de telas
tela_login = uic.loadUi("ui/login.ui")          #Tela de login
tela_main = uic.loadUi("ui/sistema_loja.ui")    #Tela principal do programa

#Configruação de botões de login
bt_login=tela_login.btn_entrar.clicked.connect(entrar)

if __name__ == "__main__":
    tela_login.show()
    log.exec()
