# Documentação do Script de Preenchimento de Datas de Aniversário via BigDataCorp

## Visão Geral

Este script em Python tem como objetivo **enriquecer um arquivo CSV de entrada**, preenchendo automaticamente a coluna **DATA ANIVERÁRIO** a partir do CPF de cada registro, utilizando a **API da BigDataCorp**.  

O fluxo principal consiste em:
- Ler um arquivo CSV de entrada;
- Normalizar os CPFs;
- Consultar a API da BigDataCorp para obter a data de nascimento;
- Preencher a coluna correspondente;
- Gerar um novo arquivo CSV de saída com os dados atualizados.

Todo o processamento ocorre de forma sequencial, com **feedback em tempo real no terminal**, indicando o progresso e possíveis erros por CPF.

---

## Estrutura Esperada do Arquivo CSV de Entrada

⚠️ **Este ponto é obrigatório e crítico para o funcionamento correto do script.**  
O arquivo CSV de entrada **DEVE** conter exatamente as colunas abaixo, respeitando os nomes conforme escritos (maiúsculas, acentuação e espaços):

- **NOME COMPLETO**
- **CPF**
- **TELEFONE COM DDD**
- **PROFISSAO**
- **INSTAGRAM**
- **DATA ANIVERÁRIO**

Mesmo que a coluna **DATA ANIVERÁRIO** esteja vazia inicialmente, ela **precisa existir no arquivo**, pois será sobrescrita pelo script durante o processamento.

Qualquer ausência, erro de grafia ou diferença no nome dessas colunas fará com que o script falhe ou se comporte de forma inesperada.

---

## Arquivos Utilizados

- **Arquivo de entrada:** `file.csv`  
  Contém os dados originais que serão processados.

- **Arquivo de saída:** `birthdates.csv`  
  Gerado automaticamente ao final do processamento, contendo os mesmos dados do arquivo de entrada, porém com a coluna **DATA ANIVERÁRIO** preenchida quando possível.

O arquivo de saída é salvo na raiz do projeto, utilizando:
- Separador `;`
- Codificação `UTF-8 com BOM (utf-8-sig)`, garantindo compatibilidade com Excel.

---

## Configuração do Ambiente

O script utiliza variáveis de ambiente para autenticação na API da BigDataCorp.  
Essas variáveis devem estar definidas em um arquivo `.env` na raiz do projeto.

Variáveis obrigatórias:
- `BIGDATA_ACCESS_TOKEN`
- `BIGDATA_TOKEN_ID`

Caso qualquer uma delas não seja encontrada, o script será interrompido imediatamente com erro, evitando chamadas inválidas à API.

---

## Dependências

O script depende das seguintes bibliotecas Python:

- `pandas` – leitura, manipulação e gravação de arquivos CSV
- `requests` – comunicação HTTP com a API da BigDataCorp
- `python-dotenv` – carregamento das variáveis de ambiente
- `datetime` – conversão e formatação de datas
- `typing` – tipagem opcional para melhor clareza do código

Todas devem estar instaladas no ambiente antes da execução.

---

## Funcionamento Interno

### Carregamento do CSV

O arquivo de entrada é carregado em um DataFrame do pandas.  
Durante esse processo, a coluna **CPF** é normalizada, removendo qualquer caractere não numérico, garantindo que o CPF seja enviado à API apenas com dígitos.

---

### Consulta à API da BigDataCorp

Para cada CPF:
- É feita uma requisição HTTP `POST` para o endpoint de pessoas da BigDataCorp;
- O CPF é enviado como critério de busca;
- O script tenta extrair a data de nascimento retornada no dataset `basic_data`.

Caso a API não retorne dados válidos, ou a estrutura esperada não esteja presente, o valor retornado será `None`, e a coluna **DATA ANIVERÁRIO** permanecerá vazia para aquele registro.

A data, quando encontrada, é convertida para o formato brasileiro:

DD/MM/AAAA

---

### Preenchimento da Coluna DATA ANIVERÁRIO

O preenchimento ocorre linha a linha, com:
- Contador de progresso exibido no terminal;
- Mensagem de sucesso para cada CPF processado corretamente;
- Mensagem de erro detalhada caso ocorra qualquer exceção durante a consulta.

Esse feedback permite acompanhar o processamento mesmo em arquivos grandes.

---

### Geração do Arquivo Final

Após o processamento de todos os registros:
- O DataFrame final é exibido no terminal;
- Um novo arquivo CSV é salvo com o nome definido (`birthdates.csv`);
- O arquivo contém todos os dados originais mais a coluna **DATA ANIVERÁRIO** atualizada.

---

## Fluxo de Execução

O script segue a seguinte ordem lógica:

1. Carregamento das variáveis de ambiente
2. Leitura do CSV de entrada
3. Normalização dos CPFs
4. Consulta da API CPF a CPF
5. Preenchimento da coluna DATA ANIVERÁRIO
6. Salvamento do CSV final

A execução inicia automaticamente ao rodar o arquivo Python, através do bloco principal (`main`).

---

## Considerações Importantes

- O script depende totalmente da disponibilidade da API da BigDataCorp.
- CPFs inválidos ou inexistentes podem não retornar data de nascimento.
- O tempo de execução varia conforme a quantidade de registros e a latência da API.
- O uso de `timeout` evita que o script fique travado indefinidamente em uma requisição.

---

## Conclusão

Este script fornece uma solução simples, direta e automatizada para enriquecimento de dados pessoais a partir de CPFs, desde que o **arquivo CSV de entrada siga rigorosamente a estrutura exigida**, especialmente no que diz respeito às colunas:

**NOME COMPLETO, CPF, TELEFONE COM DDD, PROFISSAO, INSTAGRAM, DATA ANIVERÁRIO**

Qualquer divergência nesses nomes comprometerá o funcionamento do processo.