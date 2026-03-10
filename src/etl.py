import csv
import os
from typing import Dict, List


CAMPOS_OBRIGATORIOS = ["nome", "conta", "cartao"]


def extrair_dados(caminho_arquivo: str) -> List[Dict[str, str]]:
    """Lê o arquivo CSV de entrada e retorna os registros de clientes."""
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(
            f"Arquivo de entrada não encontrado: {caminho_arquivo}"
        )

    with open(caminho_arquivo, mode="r", encoding="utf-8", newline="") as arquivo_csv:
        leitor = csv.DictReader(arquivo_csv)

        if leitor.fieldnames is None:
            raise ValueError("O arquivo CSV de entrada está vazio ou sem cabeçalho.")

        campos_ausentes = [
            campo for campo in CAMPOS_OBRIGATORIOS if campo not in leitor.fieldnames
        ]
        if campos_ausentes:
            raise ValueError(
                "O arquivo CSV não possui todas as colunas obrigatórias: "
                + ", ".join(campos_ausentes)
            )

        return list(leitor)


def transformar_dados(clientes: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Limpa os dados e adiciona uma mensagem personalizada para cada cliente."""
    clientes_transformados = []

    for cliente in clientes:
        nome = cliente.get("nome", "").strip()
        conta = cliente.get("conta", "").strip()
        cartao = cliente.get("cartao", "").strip()

        if not nome and not conta and not cartao:
            continue

        ultimos_4 = cartao[-4:] if cartao else ""
        mensagem = (
            f"Olá, {nome}! Sua conta {conta} está pronta para receber novas "
            f"oportunidades. Confira os benefícios disponíveis para o seu cartão "
            f"final {ultimos_4}."
        )

        clientes_transformados.append(
            {
                "nome": nome,
                "conta": conta,
                "cartao": cartao,
                "mensagem": mensagem,
            }
        )

    return clientes_transformados


def carregar_dados(clientes: List[Dict[str, str]], caminho_arquivo: str) -> None:
    """Grava o resultado transformado em um novo arquivo CSV."""
    diretorio_saida = os.path.dirname(caminho_arquivo)
    if diretorio_saida:
        os.makedirs(diretorio_saida, exist_ok=True)

    with open(caminho_arquivo, mode="w", encoding="utf-8", newline="") as arquivo_csv:
        campos_saida = CAMPOS_OBRIGATORIOS + ["mensagem"]
        escritor = csv.DictWriter(arquivo_csv, fieldnames=campos_saida)
        escritor.writeheader()
        escritor.writerows(clientes)


def main() -> None:
    """Executa o pipeline ETL completo."""
    diretorio_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    caminho_entrada = os.path.join(diretorio_raiz, "data", "clientes.csv")
    caminho_saida = os.path.join(diretorio_raiz, "data", "clientes_com_mensagem.csv")

    clientes_extraidos = extrair_dados(caminho_entrada)
    clientes_transformados = transformar_dados(clientes_extraidos)
    carregar_dados(clientes_transformados, caminho_saida)

    print(
        f"ETL concluído com sucesso. {len(clientes_transformados)} registros foram "
        f"salvos em: {caminho_saida}"
    )


if __name__ == "__main__":
    main()
