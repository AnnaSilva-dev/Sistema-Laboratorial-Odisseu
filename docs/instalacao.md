# Guia de Instalação – Odisseu 🐍

Este documento apresenta as instruções necessárias para instalar e executar o sistema Odisseu em um ambiente local.

## 1. Requisitos

Para instalar o Odisseu, é necessário possuir:

- Python instalado;
- Git instalado;
- Acesso ao repositório do Odisseu. 

## 2. Clonagem do repositório

Abra o terminal e execute:

```bash
git clone https://github.com/AnnaSilva-dev/Sistema-Laboratorial-Odisseu.git 
```

## 3. Criação do ambiente virtual

Crie um ambiente virtual para instalar as dependências do projeto:

```bash
python -m venv venv
```

## 4. Ativação do ambiente virtual

Execute:

```bash
venv\Scripts\activate
```

## 5. Instalação das dependências

Com o ambiente virtual ativado, instale as dependências:

```bash
pip install -r requirements.txt
```

## 6. Preparação do banco de dados

Execute as migrações para preparar o banco de dados:

```bash
python manage.py migrate
```

## 7. Criação do usuário administrador

Para criar um superusuário e permitir o acesso (administrador) ao sistema, execute:

```bash
python manage.py createsuperuser
```
Lembre-se: Informe os dados solicitados pelo terminal, como nome de usuário, endereço de e-mail e senha. 🎯

## 8. Inicialização do sistema

Inicie o servidor de desenvolvimento:

```bash
python manage.py runserver
```

## 9. Acesso ao sistema

Após iniciar o servidor, acesse o caminho http pelo navegador.

<i> O sistema Odisseu estará disponível para utilização local. 🐍 </i>

<h3 align="right">Obrigada! 🩷💚🩵</h3>
