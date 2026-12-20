<p align="center">
  
  <img src="odisseu/static/odisseu/imgs/odisseu-logo.png" width="300">
  
</p>

# Manual do Usuário – Sistema  Odisseu 🐍

## Sumário

1. [Introdução](#1-introdução)
2. [Plataforma](#2-plataforma)
3. [Público-alvo](#3-público-alvo)
4. [Login e primeiro acesso](#4-login-e-primeiro-acesso)
5. [Função Esqueci a Senha](#5-função-esqueci-a-senha)
6. [Símbolos e convenções](#6-símbolos-e-convenções)
   - [6.1 Tela principal](#61-tela-principal)
   - [6.2 Paginação](#62-paginação)
   - [6.3 Temas](#63-temas)
7. [Funcionalidades](#7-funcionalidades)
   - [7.1 Cadastro de pacientes](#71-cadastro-de-pacientes)
   - [7.2 Agendamento de exames](#72-agendamento-de-exames)
   - [7.3 Rotina laboratorial](#73-rotina-laboratorial)
   - [7.4 Digitação de resultados](#74-digitação-de-resultados)
   - [7.5 Liberação de resultados](#75-liberação-de-resultados)
   - [7.6 Gerenciamento de usuários](#76-gerenciamento-de-usuários)
   - [7.7 Pacientes](#77-pacientes)
   - [7.8 Histórico de exames](#78-histórico-de-exames)
8. [Área do paciente](#8-área-do-paciente)
   - [8.1 Autenticação](#81-autenticação)
   - [8.2 Histórico de exames realizados](#82-histórico-de-exames-realizados)
9. [Considerações finais](#9-considerações-finais)

## 1. Introdução

O sistema de gestão laboratorial Odisseu foi desenvolvido para laboratórios de análises clínicas, com o objetivo de auxiliar no gerenciamento das atividades realizadas nesses espaços. A plataforma reúne recursos para organizar a rotina laboratorial e os processos relacionados ao atendimento, aos pacientes, aos exames e aos resultados.

Este manual tem como finalidade orientar os usuários na utilização das principais funcionalidades do sistema. Ao longo do documento, são apresentadas as telas, os recursos e as instruções para a execução das atividades de acordo com o perfil de cada usuário.

O Odisseu foi desenvolvido considerando a realidade de laboratórios de pequeno e médio porte, buscando otimizar seus processos de maneira organizada e adequada às demandas desses estabelecimentos.

## 2. Plataforma

O Odisseu é um aplicativo web, acessível pela internet por meio de navegadores. O sistema foi testado nos navegadores Google Chrome, Mozilla Firefox e Microsoft Edge.

## 3. Público-alvo

O sistema é destinado a laboratórios de análises clínicas de pequeno e médio porte. Seu público inclui profissionais responsáveis pelo gerenciamento e pela execução das atividades da rotina laboratorial, além dos pacientes cadastrados.

O sistema contempla diferentes perfis de usuários, como administradores, farmacêuticos, técnicos laboratoriais, secretários e pacientes. Cada perfil possui acesso às funcionalidades necessárias para suas atividades.

## 4. Login e primeiro acesso

O acesso ao Odisseu é realizado pela tela de login, utilizando as credenciais cadastradas para cada usuário.

O administrador realiza o primeiro acesso com as credenciais previamente definidas pela equipe responsável pelo sistema. Após entrar, poderá gerenciar os demais usuários e suas respectivas permissões.

Os demais profissionais, como técnicos, farmacêuticos e secretários, recebem suas credenciais por meio do cadastro realizado pelo administrador. No primeiro acesso, recomenda-se alterar a senha inicial para uma senha pessoal, aumentando a segurança da conta.

Após definir a nova senha, o usuário poderá acessar normalmente o sistema. As funcionalidades disponíveis dependerão do perfil atribuído.

<p align="center">
  
  <img src="docs/imagens/login.png" width="600">
  
</p>

## 5. Função Esqueci a Senha

A função **Esqueci a Senha** permite recuperar o acesso ao sistema quando o usuário não se lembra da senha.

Ao selecionar essa opção na tela de login, o usuário deverá informar o endereço de e-mail cadastrado em sua conta. Após a validação dos dados, serão apresentadas as orientações necessárias para redefinir a senha. Depois de cadastrar uma nova senha, poderá entrar no sistema utilizando as novas credenciais.

<p align="center">
  
  <img src="docs/imagens/recuperar-senha.png" width="600">
  
</p>

## 6. Símbolos e convenções

### 6.1 Tela principal

A página inicial apresenta o painel principal do Odisseu e permite visualizar informações gerais sobre a rotina laboratorial.

No lado esquerdo da tela está o menu de navegação, que reúne as funcionalidades do sistema, organizadas nas categorias Recepção, Rotina, Resultados, Relatórios e Configuração.

Na parte superior são exibidas uma saudação ao usuário autenticado e a data atual. Na área central são apresentados indicadores referentes aos pacientes atendidos no dia, aos resultados pendentes e aos tipos de exames cadastrados, além de um painel com o desempenho mensal do laboratório.

À direita, o quadro **Ações rápidas** disponibiliza atalhos para operações frequentes, como cadastrar pacientes, agendar exames, digitar resultados e imprimir a rotina. O menu lateral também permite acessar as configurações, a ajuda do sistema e a opção **Sair**, utilizada para encerrar a sessão.

![Página inicial do Odisseu](imagens/pagina-inicial.png)

### 6.2 Paginação

A função de paginação organiza os registros exibidos pelo sistema em diferentes páginas, facilitando a visualização e a navegação entre os dados. Os controles permitem acessar a primeira página, retornar à página anterior ou avançar para a próxima.

<p align="center">
  
  <img src="docs/imagens/paginacao.png" width="600">
  
</p>


### 6.3 Temas

A função de troca de tema permite alternar entre o modo claro e o modo escuro do Odisseu. Para isso, basta clicar no ícone do sol, correspondente ao tema claro, ou no ícone da lua, correspondente ao tema escuro. A alteração modifica a aparência da interface e oferece opções de conforto visual.

## 7. Funcionalidades

O sistema permite o gerenciamento dos seguintes módulos:

- **Recepção:** agendamento de exames; cadastro e consulta de pacientes; cadastro, edição e gerenciamento de usuários; ativação e inativação de usuários.
- **Rotina laboratorial:** consulta de rotinas por data; visualização de pacientes e exames agendados; acesso à rotina diária e acompanhamento dos exames previstos.
- **Resultados:** consulta, digitação e edição de resultados; consulta de resultados pendentes; liberação após conferência.
- **Relatórios:** consulta de relatórios laboratoriais e acompanhamento de informações sobre exames realizados e dados da rotina.
- **Ajuda e configuração:** personalização de avatar, consulta às informações de ajuda e acesso ao manual do usuário.

As funcionalidades disponíveis podem variar conforme o perfil de acesso do usuário.

### 7.1 Cadastro de pacientes

A página de cadastro permite registrar os dados pessoais dos pacientes no Odisseu, incluindo nome, telefone, CPF, CNS, data de nascimento e e-mail.

Para realizar o cadastro, preencha os campos solicitados no formulário e clique no botão **Cadastrar paciente**. As informações registradas poderão ser utilizadas posteriormente no agendamento de exames e no gerenciamento da rotina laboratorial.

<p align="center">
  
  <img src="docs/imagens/cadastro-paciente.png" width="600">
  
</p>


### 7.2 Agendamento de exames

A página de agendamento permite selecionar o paciente, os exames que serão realizados, a data do agendamento e o solicitante.

Para facilitar a localização dos pacientes, o sistema disponibiliza uma busca por nome, CPF ou CNS. O botão **Selecionar todos** permite marcar todos os exames disponíveis de uma só vez. Após preencher e conferir as informações, clique em **Agendar exame** para registrar o agendamento.

<p align="center">
  
  <img src="docs/imagens/agendamento-exames.png" width="600">
  
</p>

### 7.3 Rotina laboratorial

A rotina laboratorial pode ser acessada pela página **Consultar rotinas**. Nela, o usuário visualiza e organiza os agendamentos de exames conforme a data selecionada no filtro.

Quando necessário, é possível excluir agendamentos por meio do botão **Excluir agendamento**. O sistema também disponibiliza a opção de imprimir a rotina laboratorial, permitindo obter uma versão impressa dos agendamentos e auxiliar na organização das atividades do laboratório.
<p align="center">
  
  <img src="docs/imagens/consulta-rotinas.png" width="600">
  
</p>

### 7.4 Digitação de resultados

A página de digitação de resultados permite registrar os resultados dos exames realizados pelos pacientes. Os pacientes são apresentados em seções que contêm seus nomes e CPFs.

Ao clicar no botão **Exames**, são exibidos os exames previamente agendados. Em seguida, ao selecionar **Digitar resultado**, são apresentados os campos correspondentes aos parâmetros do exame. Insira os valores obtidos na análise laboratorial, confira as informações e salve os resultados no sistema para armazenamento e consulta posterior.

<p align="center">
  
  <img src="docs/imagens/digitacao-resultados.png" width="600">
  
</p>

### 7.5 Liberação de resultados

A página de liberação permite disponibilizar os resultados dos exames após a conferência das informações registradas. A conferência pode ser realizada por meio do botão **Revisar**.

A opção **Liberar Selecionados** permite selecionar vários resultados e liberá-los de uma só vez. Somente os resultados liberados ficam disponíveis para consulta pelo paciente.

<p align="center">
  
  <img src="docs/imagens/liberacao-resultados.png" width="600">
  
</p>

### 7.6 Gerenciamento de usuários

#### 7.6.1 Usuários

A página de usuários permite ao administrador gerenciar as contas cadastradas no Odisseu. Nela, é possível visualizar a lista de usuários, editar informações por meio do botão **Editar** e inativar contas quando necessário.

Não é possível inativar um usuário administrador quando ele for o único administrador do sistema.

<p align="center">
  
  <img src="docs/imagens/gerenciamento-usuarios.png" width="600">
  
</p>

Para cadastrar um novo usuário, clique em **Cadastrar Novo Usuário** nessa tela e preencha os campos solicitados: nome, sobrenome, e-mail, nome de usuário (credencial de acesso), senha e tipo de perfil.

A senha é definida pelo administrador no momento do cadastro. Recomenda-se que o novo usuário a altere no primeiro acesso, por motivos de segurança. Após conferir as informações, conclua o cadastro. O usuário poderá acessar o sistema com suas credenciais, respeitando as permissões do perfil selecionado.



### 7.7 Pacientes

#### 7.7.1 Gerenciamento de dados do paciente

A página de pacientes cadastrados permite pesquisar registros por nome, CPF ou CNS, consultar informações e atualizar os dados cadastrais dos pacientes registrados no Odisseu.

Por meio dessa funcionalidade, é possível editar dados pessoais e gerar uma nova senha de acesso para o paciente. Conforme o procedimento descrito no sistema, a nova senha é enviada ao e-mail cadastrado.
<p align="center">
  
  <img src="docs/imagens/gerenciamento-pacientes.png" width="600">
  
</p>

### 7.8 Histórico de exames

Na página de pacientes, o botão **Histórico de exames** permite visualizar o histórico de exames de cada paciente. É possível acompanhar o status de cada exame — liberado ou aguardando liberação — e consultar o respectivo laudo quando estiver disponível.

Essa funcionalidade facilita o acompanhamento dos registros laboratoriais e o acesso às informações dos exames realizados.
<p align="center">
  
  <img src="docs/imagens/historico-exames.png" width="600">
  
</p>

## 8. Área do paciente

### 8.1 Autenticação

A área do paciente permite consultar o histórico de exames realizados no laboratório por meio de um acesso individual ao Odisseu.

Para autenticar-se, o paciente deve informar seu CPF e a senha de acesso gerada em seu cadastro e enviada ao e-mail cadastrado.

<p align="center">
  
  <img src="docs/imagens/area-paciente-login.png" width="600">
  
</p>

### 8.2 Histórico de exames realizados

Após entrar no sistema, o paciente poderá visualizar seu histórico de exames, consultar o status de cada um e acessar os respectivos laudos quando estiverem disponíveis.

A página disponibiliza filtros por data, permitindo selecionar um período específico e visualizar os exames correspondentes. Dessa forma, os registros podem ser consultados de maneira mais organizada.

<p align="center">
  
  <img src="docs/imagens/historico-paciente.png" width="600">
  
</p>

## 9. Considerações finais

Este manual apresentou as principais funcionalidades do Odisseu e orientou os usuários quanto à utilização dos recursos e à execução das atividades disponíveis na plataforma. Foram descritos procedimentos para gerenciamento de usuários, administração dos dados dos pacientes, acompanhamento do histórico de exames e acesso à área destinada aos pacientes.

A utilização correta do sistema contribui para organizar as informações, facilitar o acompanhamento dos exames e proporcionar maior agilidade na consulta aos resultados e laudos. Recomenda-se que os usuários sigam as orientações deste manual, respeitando os níveis de acesso e as responsabilidades atribuídas a cada perfil.

Ressalta-se a importância de manter a confidencialidade das informações, utilizar adequadamente as credenciais de acesso e assegurar o tratamento responsável dos dados dos pacientes, em conformidade com as normas de segurança e proteção de dados aplicáveis.

Este manual constitui um material de apoio para a utilização do Odisseu e pode ser consultado sempre que surgirem dúvidas durante a realização dos procedimentos.

## Obrigada! 🐍
Team  Odisseu  🩷💚🩵 
