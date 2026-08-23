# Consulta CNPJ - BrasilAPI

## Sobre o projeto

Este projeto nasceu com a ideia de consolidar os estudos de **consumo de API por código**, colocando em prática, de forma direta, como uma aplicação se comunica com um serviço externo, envia parâmetros e trata a resposta recebida.

A API escolhida foi a [**BrasilAPI**](https://brasilapi.com.br/), que tem como principal finalidade ser **gratuita** e disponibilizar de maneira aberta diversos dados públicos brasileiros (CNPJ, CEP, bancos, feriados, entre outros). Neste projeto, o endpoint utilizado é o de **consulta de CNPJ**.

## 📸 Demonstração

### Menu principal
<img width="700" alt="Interface do CONSULTERMINAL" src="https://github.com/user-attachments/assets/9fbbe178-06fb-4ee0-81bf-4bbbe09b7df1" />

### Resultado da consulta
<img width="700" alt="Resultado de uma consulta de CNPJ" src="https://github.com/user-attachments/assets/d29a1a4e-8479-440b-bb87-5a8d15bc909d" />

## Versões

O estudo foi dividido em duas versões, para explorar o mesmo consumo de API em contextos diferentes:

### Versão Terminal (`request.py`)

Uma aplicação de linha de comando que apresenta um menu ao usuário, recebe o CNPJ digitado e imprime as informações formatadas diretamente no terminal. É a versão mais próxima do "cru", onde o foco é entender o fluxo básico:

- Montar a URL da requisição
- Chamar `requests.get(...)`
- Interpretar o `status_code`
- Trabalhar com o JSON retornado

### Versão Web (`app.py` + `routes.py` + `templates/`)

Uma versão web construída com **Flask**, que consolida os conceitos de **métodos HTTP**, principalmente o **GET** e o **POST**:

- **GET** é usado tanto para carregar a página inicial quanto para chamar a BrasilAPI
- **POST** é usado para receber o CNPJ enviado pelo formulário do usuário

A mesma lógica de consumo da API é reaproveitada, mas agora encaixada em uma rota Flask que renderiza o resultado em um template HTML.

> **Observação sobre a autoria do código:** a parte de **front-end** (HTML/CSS dos templates) foi feita com **auxílio de IA**, já que o foco do estudo é o consumo de API e não o design da interface. Já todo o **código que roda por trás** (consumo da API, rotas Flask, tratamento de erros e lógica em Python) foi escrito **sem auxílio de IA**, pois é justamente o ponto central do aprendizado deste projeto.

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Rode a versão terminal:

```bash
python request.py
```

Rode a versão web:

```bash
python app.py
```

E acesse `http://127.0.0.1:5000/` no navegador.

## Conclusão

É um projeto **simples**, mas **extremamente importante para o entendimento** de como funciona, na prática, o consumo de APIs, o tratamento de respostas e a diferença entre os métodos HTTP em uma aplicação real.