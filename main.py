import os
import pandas as pd
import requests
from datetime import datetime
from dotenv import load_dotenv
from typing import Optional

# ==========================================================
# CONFIGURAÇÃO
# ==========================================================

load_dotenv()

BIGDATA_ACCESS_TOKEN = os.getenv("BIGDATA_ACCESS_TOKEN")
BIGDATA_TOKEN_ID = os.getenv("BIGDATA_TOKEN_ID")

if not BIGDATA_ACCESS_TOKEN or not BIGDATA_TOKEN_ID:
    raise RuntimeError("Variáveis BIGDATA_ACCESS_TOKEN ou BIGDATA_TOKEN_ID não encontradas no .env")

API_URL = "https://plataforma.bigdatacorp.com.br/pessoas"
ARQUIVO_ENTRADA = "file.csv"
ARQUIVO_SAIDA = "birthdates.csv"

# ==========================================================
# FUNÇÕES
# ==========================================================

def load_df() -> pd.DataFrame:
    """
    Carrega o CSV de entrada e normaliza a coluna CPF.
    """
    df = pd.read_csv(ARQUIVO_ENTRADA)

    df["CPF"] = (
        df["CPF"]
        .astype(str)
        .str.replace(r"\D", "", regex=True)
    )

    return df


def birthdate(cpf: str) -> Optional[str]:
    """
    Consulta a API da BigDataCorp e retorna a data de nascimento
    no formato brasileiro (DD/MM/YYYY).
    """
    headers = {
        "AccessToken": BIGDATA_ACCESS_TOKEN,
        "TokenId": BIGDATA_TOKEN_ID,
        "Content-Type": "application/json"
    }

    payload = {
        "q": f"doc{{{cpf}}}",
        "Datasets": "basic_data"
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    try:
        birth_date = data["Result"][0]["BasicData"]["BirthDate"]
    except (KeyError, IndexError, TypeError):
        return None

    return datetime.fromisoformat(
        birth_date.replace("Z", "+00:00")
    ).strftime("%d/%m/%Y")


def preencher_datas_aniversario(df: pd.DataFrame) -> pd.DataFrame:
    """
    Preenche a coluna DATA ANIVERÁRIO no DataFrame com feedback no terminal.
    """
    total = len(df)
    processados = 0

    print(f"Iniciando processamento de {total} registros...\n")

    def processar_cpf(cpf: str) -> Optional[str]:
        nonlocal processados
        processados += 1

        try:
            data = birthdate(cpf)
            print(f"[{processados}/{total}] CPF {cpf} processado com sucesso")
            return data
        except Exception as e:
            print(f"[{processados}/{total}] ERRO no CPF {cpf}: {e}")
            return None

    df["DATA ANIVERÁRIO"] = df["CPF"].apply(processar_cpf)

    print("\nProcessamento finalizado.")
    return df


def salvar_csv(df: pd.DataFrame) -> None:
    """
    Salva o DataFrame final em CSV na raiz do projeto.
    """
    df.to_csv(
        ARQUIVO_SAIDA,
        index=False,
        sep=";",
        encoding="utf-8-sig"
    )

    print(f"\nArquivo '{ARQUIVO_SAIDA}' criado com sucesso na raiz do projeto.")


# ==========================================================
# MAIN
# ==========================================================

def main():
    df = load_df()
    df = preencher_datas_aniversario(df)
    print(df)
    salvar_csv(df)


if __name__ == "__main__":
    main()