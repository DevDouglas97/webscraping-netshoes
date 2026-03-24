# Web Scraping - Netshoes

## Descrição

Projeto de automação desenvolvido em Python para coleta de dados de produtos no site da Netshoes.

A aplicação navega automaticamente pelas páginas, realiza o carregamento dinâmico dos produtos (scroll) e extrai informações relevantes como nome e preços.

A ferramenta pode ser utilizada para monitoramento de preços em e-commerce, auxiliando afiliados na identificação de oportunidades de venda e análise de mercado.

---

##  Objetivo

Automatizar a coleta de dados de produtos para:

* Monitoramento de preços
* Análise de mercado
* Comparação de produtos
* Redução de tarefas manuais

---

##  Tecnologias utilizadas

* Python
* Selenium
* WebDriver

---

##  Funcionamento

1. Acessa o site da Netshoes
2. Realiza rolagem da página para carregar todos os produtos (lazy loading)
3. Coleta informações como:

   * Nome do produto
   * Preço atual
   * Preço anterior (quando disponível)
4. Percorre múltiplas páginas automaticamente
5. Exibe os dados no terminal

---

## Abordagem

Inicialmente, o scroll foi implementado utilizando envio de teclas (`ARROW_DOWN`), simulando o comportamento do usuário para carregar os produtos.

Essa abordagem permitiu validar rapidamente a solução e entender o comportamento do site.
Futuramente desenvolver abordagem mais robusta, utilizando script javascript. 

---


## Como executar

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/webscraping-netshoes.git
```

2. Acesse a pasta:

```bash
cd webscraping-netshoes
```

3. Instale as dependências:

```bash
pip install selenium
```

4. Execute o projeto:

```bash
python main.py
```

---

## Observações

Este projeto foi desenvolvido para fins educacionais.

O site utiliza carregamento dinâmico (lazy loading), sendo necessário simular a rolagem da página para que os dados sejam carregados corretamente.

---



## Autor

Desenvolvido por Douglas Paz
