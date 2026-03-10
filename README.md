# ETL de Mensagens para Clientes

## Descrição
Este projeto apresenta um pipeline ETL simples em Python para leitura de dados fictícios de clientes a partir de um arquivo CSV local, transformação das informações com limpeza básica dos campos e geração de mensagens personalizadas, e gravação do resultado em um novo arquivo CSV.

O foco está em demonstrar entendimento prático do fluxo **Extract, Transform, Load** com uma solução enxuta, legível e organizada, pronta para portfólio.

## Objetivo
O objetivo deste desafio é mostrar, de forma clara, como um processo ETL pode ser implementado sem depender de APIs externas ou bibliotecas adicionais. A proposta é trabalhar com dados locais, aplicar uma transformação útil de negócio e entregar um resultado persistido em outro arquivo.

## Fluxo ETL

### 1. Extract
Na etapa de extração, o script lê o arquivo [`data/clientes.csv`](data/clientes.csv) utilizando `csv.DictReader`, validando a presença das colunas obrigatórias:

- `nome`
- `conta`
- `cartao`

### 2. Transform
Na transformação, o projeto:

- remove espaços em branco extras com `strip()`
- ignora linhas totalmente vazias
- captura os últimos 4 caracteres do campo `cartao`
- gera uma mensagem personalizada para cada cliente

Formato da mensagem:

```text
Olá, {nome}! Sua conta {conta} está pronta para receber novas oportunidades. Confira os benefícios disponíveis para o seu cartão final {ultimos_4}.
```

### 3. Load
Na etapa de carga, os dados transformados são gravados no arquivo [`data/clientes_com_mensagem.csv`](data/clientes_com_mensagem.csv), adicionando a nova coluna `mensagem`.

## Estrutura de Pastas

```text
etl-mensagens-clientes/
|-- data/
|   |-- clientes.csv
|   |-- clientes_com_mensagem.csv
|-- src/
|   |-- etl.py
|-- .gitignore
|-- README.md
|-- requirements.txt
```

## Tecnologias Utilizadas

- Python 3
- `csv`
- `os`

Todas as bibliotecas utilizadas fazem parte da biblioteca padrão do Python.

## Como Executar

1. Clone este repositório.
2. Acesse a pasta do projeto.
3. Execute o script ETL:

```bash
python src/etl.py
```

Ao final da execução, o arquivo `data/clientes_com_mensagem.csv` será criado ou atualizado com os dados transformados.

## Exemplo de Entrada

Arquivo [`data/clientes.csv`](data/clientes.csv):

```csv
nome,conta,cartao
 Ana Souza , 12345-6 , 4587-1234
Carlos Lima, 98765-0, 9999-XXXX
 Mariana Costa, 45678-9 , 7410-ABCD
```

## Exemplo de Saída

Arquivo [`data/clientes_com_mensagem.csv`](data/clientes_com_mensagem.csv):

```csv
nome,conta,cartao,mensagem
Ana Souza,12345-6,4587-1234,"Olá, Ana Souza! Sua conta 12345-6 está pronta para receber novas oportunidades. Confira os benefícios disponíveis para o seu cartão final 1234."
Carlos Lima,98765-0,9999-XXXX,"Olá, Carlos Lima! Sua conta 98765-0 está pronta para receber novas oportunidades. Confira os benefícios disponíveis para o seu cartão final XXXX."
Mariana Costa,45678-9,7410-ABCD,"Olá, Mariana Costa! Sua conta 45678-9 está pronta para receber novas oportunidades. Confira os benefícios disponíveis para o seu cartão final ABCD."
```

## Melhoria Futura Opcional com Pandas
Como evolução futura, este projeto pode ganhar uma segunda versão com `pandas` para facilitar operações em lote, validações tabulares e manipulação de colunas de forma mais analítica.

Essa versão seria útil principalmente quando:

- o volume de dados crescer
- houver necessidade de filtros e agregações adicionais
- o pipeline passar a integrar múltiplas fontes de dados

Mesmo assim, a implementação principal deste repositório permanece intencionalmente baseada apenas na biblioteca padrão, para evidenciar domínio do fluxo ETL sem dependências externas.

## Aprendizados

- estruturação de um pipeline ETL simples e reutilizável
- leitura e escrita de arquivos CSV com Python nativo
- separação clara entre extração, transformação e carga
- aplicação de regras de limpeza e enriquecimento de dados
- organização de projeto com foco em portfólio e legibilidade

## Autor

Desenvolvido por **Lucas Souza** (`LucasEdu07`) como projeto de portfólio para demonstrar fundamentos de Engenharia de Dados e automação com Python.
