import database.database as db
from typing import Any, Optional, Union
from sqlcipher3 import dbapi2 as sqlite3


def insert(tabela: str, colunas: tuple[str, ...], values: tuple[Any, ...]) -> str:
    """Insere um novo registro em uma tabela do banco de dados.

    Args:
        tabela: Nome da tabela onde os dados serão inseridos.
        colunas: Tupla contendo os nomes das colunas da tabela.
        values: Tupla contendo os valores correspondentes a cada coluna.

    Returns:
        Uma mensagem indicando se o cadastro foi concluído com sucesso ou
        a descrição do erro ocorrido.

    Example:
        >>> insert("Cliente", ("nome", "sobrenome"), ("João", "Silva"))
    """
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    colunas_str = ", ".join(colunas)
    placeholders = ", ".join(["?"] * len(values))
    query = f"INSERT INTO {tabela} ({colunas_str}) VALUES ({placeholders})"

    try:
        cursor.execute(query, values)
        conn.commit()
        return f"Cadastro de {tabela} concluido com sucesso"

    except Exception as e:
        conn.rollback()
        return f"Erro ao adicionar {tabela}\nErro: {e}"

    finally:
        conn.close()


def select(tabela: str, colunas: str, id: int) -> Union[Optional[tuple[Any, ...]], str]:
    """Busca um único registro em uma tabela filtrando pelo seu ID.

    Assume que a chave primária da tabela segue o padrão 'id<NomeDaTabela>'
    (ex: 'idCliente').

    Args:
        tabela: Nome da tabela a ser consultada.
        colunas: String com os nomes das colunas separados por vírgula (ou '*').
        id: Identificador numérico (chave primária) do registro buscado.

    Returns:
        Uma tupla com os dados encontrados, None se o ID não existir, ou
        uma string com a mensagem de erro caso a consulta falhe.

    Example:
        >>> select("Cliente", "idCliente, nome, sobrenome, cpf, telefone", 1)
    """
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    ID = f"id{tabela}"
    query = f"SELECT {colunas} FROM {tabela} WHERE {ID}=?"
    values = (id,)

    try:
        cursor.execute(query, values)
        dados = cursor.fetchone()
        return dados

    except Exception as e:
        conn.rollback()
        return f"Erro ao Procurar {tabela}\nErro: {e}"

    finally:
        conn.close()


def list(tabela: str, colunas: str) -> Union[list[tuple[Any, ...]], str]:
    """Lista todos os registros de uma tabela do banco de dados.

    Args:
        tabela: Nome da tabela a ser consultada.
        colunas: String com os nomes das colunas separados por vírgula,
            ou '*' para retornar todas as colunas.

    Returns:
        Uma lista de tuplas contendo os registros encontrados, ou uma string
        com a mensagem de erro caso a consulta falhe.

    Example:
        >>> list("Cliente", "*")
        >>> list("Cliente", "nome, sobrenome")
    """
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    query = f"SELECT {colunas} FROM {tabela}"

    try:
        cursor.execute(query)
        dados = cursor.fetchall()
        return dados

    except Exception as e:
        conn.rollback()
        return f"Erro ao Procurar {tabela}\nErro: {e}"

    finally:
        conn.close()


def update(tabela: str, colunas: str, values: str, id: int) -> str:
    """Atualiza os dados de um registro existente com base no seu ID.

    Assume que a chave primária da tabela segue o padrão 'id<NomeDaTabela>'.

    Args:
        tabela: Nome da tabela onde o registro será atualizado.
        colunas: String com os nomes das colunas separados por vírgula.
        values: String com os novos valores separados por vírgula, na mesma
            ordem das colunas.
        id: Identificador numérico (chave primária) do registro a ser alterado.

    Returns:
        Uma mensagem informando que o cadastro foi atualizado com sucesso ou
        a descrição do erro ocorrido.

    Example:
        >>> update("Cliente", "nome,sobrenome", "Enzo,Silva", 2)
    """
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    colunas_lista = colunas.split(",")
    values_lista = values.split(",")

    sets = ""
    for n in range(len(colunas_lista)):
        sets += f'{colunas_lista[n]} = "{values_lista[n]}", '

    sets = sets[:-2]
    ID = f"id{tabela}"
    query = f"UPDATE {tabela} SET {sets} WHERE {ID} = ?;"

    params = (id,)

    try:
        cursor.execute(query, params)
        conn.commit()
        return f"Cadastro de {tabela} Atualizado com sucesso"

    except Exception as e:
        conn.rollback()
        return f"Erro ao Atualizar {tabela}\nErro: {e}"

    finally:
        conn.close()


def delete(tabela: str, id: int) -> str:
    """Remove um registro de uma tabela com base no seu ID.

    Assume que a chave primária da tabela segue o padrão 'id<NomeDaTabela>'.

    Args:
        tabela: Nome da tabela de onde o registro será excluído.
        id: Identificador numérico (chave primária) do registro a ser removido.

    Returns:
        Uma mensagem confirmando a exclusão dos dados ou a descrição do erro
        ocorrido.

    Example:
        >>> delete("Cliente", 4)
    """
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    ID = f"id{tabela}"
    query = f"DELETE FROM {tabela} WHERE {ID}=?"
    values = (id,)

    try:
        cursor.execute(query, values)
        conn.commit()
        return f"Dados de {tabela} com ID: {id} foram Deletados com sucesso"

    except Exception as e:
        conn.rollback()
        return f"Erro ao deletar de {tabela}\nErro: {e}"

    finally:
        conn.close()

def buscar(tabela: str, colunas: str, coluna_busca: str, termo: str) -> Union[list[tuple[Any, ...]], str]:
    """Filtra registros de uma tabela usando LIKE."""
    conn = sqlite3.connect(db.db_filename)
    cursor = conn.cursor()
    cursor.execute(db.password)

    # O uso de '?' protege contra SQL Injection
    query = f"SELECT {colunas} FROM {tabela} WHERE {coluna_busca} LIKE ?  ORDER BY nome DESC"

    try:
        # Os sinais de % permitem buscar o texto em qualquer parte da palavra
        cursor.execute(query, (f"%{termo}%",))
        dados = cursor.fetchall()
        return dados

    except Exception as e:
        conn.rollback()
        return f"Erro ao Buscar em {tabela}\nErro: {e}"

    finally:
        conn.close()
