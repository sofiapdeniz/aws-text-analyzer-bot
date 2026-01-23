# Hello Kitty Text Analyzer Bot ≽^• . •^≼
![Hello Kitty Text Analyzer Bot](chatbot.png)


Este projeto é um assistente inteligente de análise de texto que combina a potência da **IA Generativa** com uma estética *kawaii* inspirada na Hello Kitty. Ele processa textos brutos (relatórios, e-mails, logs) e devolve resumos estruturados, riscos e sugestões.

---

## •ू♡ Visão Geral do Projeto

O foco deste repositório é demonstrar a implementação de uma arquitetura **100% Serverless na AWS**, integrando serviços de nuvem para criar uma aplicação escalável, segura e funcional.

### •ू♡ Tecnologias e Serviços (AWS Stack)

* **Amazon Bedrock**: Utilizado para orquestrar o modelo de IA **Amazon Nova Lite**, responsável pelo processamento de linguagem natural.
* **AWS Lambda**: O "cérebro" do backend, rodando em **Python 3.11**. Gerencia as requisições, formata os prompts e interage com o Bedrock via `boto3`.
* **Amazon API Gateway**: Porta de entrada da aplicação, expondo um endpoint REST seguro e gerenciando o tráfego HTTP/CORS.
* **IAM (Identity and Access Management)**: Configuração de roles e permissões granulares para garantir a segurança entre os serviços.

---

## •ू♡ Arquitetura da Solução

Abaixo, o fluxo de funcionamento da aplicação:



1.  **Frontend**: Interface fofa (HTML/CSS/JS) que envia o texto via `POST`.
2.  **API Gateway**: Recebe a requisição e a encaminha para a Lambda.
3.  **AWS Lambda**: Processa os dados de entrada e invoca o modelo de IA no Bedrock.
4.  **Amazon Bedrock**: Gera a resposta baseada em um `SYSTEM_PROMPT` personalizado (Persona Hello Kitty).
5.  **Resposta**: O fluxo retorna ao usuário com a análise estruturada e temática.

---

## •ू♡ Destaques da Implementação

### •ू♡ Segurança e IAM
Foi criada uma Role específica (`lambda-bedrock-role`) seguindo o princípio do menor privilégio, contendo:
* `AWSLambdaBasicExecutionRole` (para logs no CloudWatch).
* `AmazonBedrockFullAccess` (permissão para invocar modelos).

### •ू♡ Ajuste de Região (Troubleshooting)
Durante o desenvolvimento, identifiquei limitações de disponibilidade de modelos em determinadas regiões. O projeto foi migrado de `us-east-2` (Ohio) para **`us-east-1` (N. Virginia)**, onde o serviço Amazon Bedrock ofereceu o suporte necessário para o modelo Nova Lite.

### •ू♡ Personalização da IA
A Lambda foi configurada para injetar um contexto de personalidade na IA, garantindo que o retorno técnico seja sempre gentil, amigável e utilize a estética da Sanrio, sem perder a precisão da análise.

---

## •ू♡ Como Executar este Projeto

### Pré-requisitos
* Uma conta AWS com acesso ao Amazon Bedrock habilitado (us-east-1).
* Configuração de IAM Role conforme descrito acima.

### Instalação
1.  Clone o repositório.
2.  No diretório `/backend`, você encontrará o código para a **AWS Lambda**.
3.  No diretório `/frontend/js`, renomeie o arquivo `config.example.js` para `config.js` e insira a sua **Invoke URL** gerada pelo API Gateway.

```javascript
const CONFIG = {
    API_URL: "[https://sua-url-aqui.execute-api.us-east-1.amazonaws.com/prod/chat](https://sua-url-aqui.execute-api.us-east-1.amazonaws.com/prod/chat)"
};
