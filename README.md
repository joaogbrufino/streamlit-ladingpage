
<p align="center">
  <img src="https://www.unirv.edu.br/icones2023/logo_24.png" alt="Logo UniRV"/>
</p>

<h1 align="center">
 Streamlit Landing Page
</h1>




## Visão Geral

Este repositório apresenta uma Landing Page desenvolvida com Streamlit, com foco em clareza visual, organização de conteúdo e aplicação de boas práticas de estruturação de interface em Python. O projeto foi concebido como um exemplo didático para contextos acadêmicos e de prototipação rápida de aplicações web.

## Objetivos

- Demonstrar a construção de uma página de apresentação completa utilizando apenas Python e Streamlit.
- Estruturar uma interface em seções temáticas: Hero, benefícios, conteúdo programático, testemunhos, chamada final e rodapé.
- Aplicar customização visual por meio de arquivo de configuração de tema.

## Estrutura do Projeto

```text
.
├── landing_page.py
└── .streamlit/
    └── config.toml
```

## Tecnologias Utilizadas

- Python 3.12+
- Streamlit 1.55+

## Requisitos

- Ambiente Python instalado e configurado no sistema.
- `pip` disponível para instalação de dependências.

## Instalação

1. Instale o Streamlit:

```bash
python -m pip install streamlit
```

1. Verifique a instalação:

```bash
python -m streamlit --version
```

## Execução

No diretório do projeto, execute:

```bash
python -m streamlit run landing_page.py
```

## Descrição Funcional

O script principal organiza a interface nas seguintes seções:

- **Hero Section**: título, descrição, imagem de destaque e botão de chamada para ação.
- **Benefícios**: três blocos em colunas com vantagens do curso.
- **Conteúdo Programático**: módulos apresentados em expanders com tópicos internos.
- **Testemunhos**: dois depoimentos em colunas, com destaque visual informativo.
- **Chamada Final e Rodapé**: reforço de conversão e canal de contato por e-mail.

## Configuração de Tema

As cores e o estilo tipográfico são definidos em `.streamlit/config.toml`, permitindo padronização visual e separação entre lógica de aplicação e identidade gráfica.

## Reprodutibilidade

Para replicar os resultados:

- Utilize a mesma versão principal do Python (3.12 ou superior).
- Mantenha o arquivo `.streamlit/config.toml` no caminho especificado.
- Execute o projeto com `python -m streamlit run landing_page.py`.

## Possíveis Extensões

- Integração com formulário real de inscrição.
- Persistência de dados em banco relacional ou NoSQL.
- Inclusão de métricas de acesso e testes de usabilidade.
- Internacionalização de conteúdo para múltiplos idiomas.

