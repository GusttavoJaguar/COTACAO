# Documentação Técnica: Projeto COTACAO

**Autor:** Gusttavo Jaguar
**Repositório:** [COTACAO](https://github.com/GusttavoJaguar/COTACAO)

## Visão Geral do Projeto
O projeto **COTACAO** é uma aplicação web desenvolvida em Python utilizando o microframework Flask. O objetivo principal da aplicação é realizar a coleta de dados financeiros (cotações de índices globais) em tempo real através de técnicas de Web Scraping, processar esses dados e apresentá-los ao usuário final de forma visual e estruturada.

## Tecnologias e Ferramentas Utilizadas
A stack tecnológica escolhida demonstra um bom entendimento de bibliotecas fundamentais do ecossistema Python para manipulação de dados e desenvolvimento web:

| Tecnologia | Descrição / Propósito |
| :--- | :--- |
| **Python** | Linguagem de programação principal do projeto. |
| **Flask** | Microframework web utilizado para roteamento e renderização das páginas HTML. |
| **BeautifulSoup (bs4)** | Biblioteca utilizada para realizar o Web Scraping e extrair dados estruturados do HTML da página alvo. |
| **Pandas** | Biblioteca de análise de dados utilizada para estruturar as informações coletadas em DataFrames e exportá-las para CSV. |
| **Matplotlib** | Biblioteca de visualização de dados utilizada para gerar gráficos de barras dinâmicos com base nas variações percentuais das cotações. |
| **Requests** | Biblioteca utilizada para realizar requisições HTTP e obter o conteúdo da página web a ser "raspada". |
| **Gunicorn** | Servidor HTTP WSGI para Python, indicando preparação para deploy em ambientes de produção (evidenciado pelo arquivo `Procfile`). |

## Arquitetura e Funcionalidades Técnicas

### 1. Web Scraping e Coleta de Dados
A aplicação realiza requisições HTTP para o portal financeiro *Investing.com*. Utilizando a biblioteca `BeautifulSoup`, o script localiza a tabela de cotações através de classes CSS específicas (`datatable-v2_body__8TXQk`) e itera sobre as linhas (`<tr>`) e colunas (`<td>`) para extrair os dados.

### 2. Processamento e Limpeza de Dados
O projeto demonstra preocupação com a qualidade dos dados. Foi implementada uma função dedicada (`limpar_valor`) para tratar as strings coletadas, removendo símbolos de porcentagem (`%`), ajustando separadores decimais e de milhar, e convertendo os valores para o tipo `float`. Isso é essencial para permitir cálculos e plotagem de gráficos.

### 3. Visualização de Dados
Utilizando o `Pandas`, os dados são estruturados em um DataFrame. Em seguida, o `Matplotlib` é acionado para gerar um gráfico de barras que ilustra a variação percentual dos índices. O código demonstra lógica condicional na visualização: barras verdes para variações positivas e vermelhas para variações negativas, melhorando a experiência do usuário. O gráfico gerado é salvo estaticamente e servido pela aplicação Flask.

### 4. Exportação de Dados
Além da visualização web, a aplicação exporta os dados coletados para um arquivo CSV (`cotacoes.csv`), permitindo análises posteriores ou integrações com outras ferramentas.

## Nível Técnico (Júnior Avançado / Pleno Iniciante)
Este projeto evidencia competências sólidas que alinham o desenvolvedor entre os níveis Júnior Avançado e Pleno Iniciante:

*   **Integração de Múltiplas Bibliotecas:** O desenvolvedor conseguiu integrar com sucesso bibliotecas de propósitos distintos (Web, Scraping, Dados e Visualização) em um fluxo de trabalho coeso.
*   **Tratamento de Dados:** A implementação de funções de limpeza de dados demonstra maturidade, entendendo que dados do mundo real (especialmente via scraping) raramente vêm prontos para uso.
*   **Preparação para Deploy:** A presença de arquivos como `Procfile` e `requirements.txt` com `gunicorn` indica conhecimento sobre como preparar uma aplicação para ser hospedada em plataformas como Heroku ou Render.
*   **Boas Práticas:** O código é modularizado em funções (`limpar_valor`, `coletar_cotacoes`, `gerar_grafico`), o que facilita a manutenção e leitura.
