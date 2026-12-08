# CloudContentOps

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![PowerShell](https://img.shields.io/badge/PowerShell-5.1%2B-blue)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-2088FF)
![Buffer](https://img.shields.io/badge/Integration-Buffer-black)

## Sobre o projeto

CloudContentOps é um projeto de automação voltado à documentação, preparação, aprovação e publicação de conteúdo técnico.

O projeto surgiu da necessidade de automatizar tarefas repetitivas relacionadas à iniciativa **100 Days of Cloud (AWS)**, permitindo maior foco na execução dos laboratórios e na consolidação do conhecimento técnico.

## Objetivos

- Automatizar a coleta de informações dos laboratórios.
- Padronizar a documentação técnica.
- Preparar conteúdos para publicação no LinkedIn.
- Implementar um fluxo de aprovação humana.
- Integrar o processo de publicação ao Buffer.
- Garantir segurança, rastreabilidade e controle das operações.
- Construir uma solução reutilizável em diferentes projetos.

## Arquitetura proposta

```mermaid
flowchart TD
    A[Laboratório AWS] --> B[Repositório de documentação]
    B --> C[CloudContentOps]
    C --> D[Preparação de conteúdo]
    D --> E{Aprovação humana}
    E -->|Aprovado| F[Buffer API]
    E -->|Revisão| D
    F --> G[LinkedIn]
```

## Stack tecnológica

| Tecnologia | Finalidade |
|---|---|
| PowerShell | Automação local |
| Python | Processamento e integração |
| Git | Controle de versão |
| GitHub Actions | Pipelines de automação |
| Buffer API | Agendamento de publicações |
| JSON | Estruturação de dados |

## Segurança

- Credenciais mantidas fora do código-fonte.
- Utilização de variáveis de ambiente.
- Aprovação obrigatória antes do agendamento.
- Modo de simulação para testes.
- Registro das operações executadas.

## Projeto piloto

O primeiro caso de uso será a iniciativa [100 Days of Cloud (AWS)](https://github.com/ronayrton/100-days-of-cloud-aws).

## Roadmap

Acompanhe a evolução do projeto em [ROADMAP.md](ROADMAP.md).

## Status

Projeto em desenvolvimento incremental. As funcionalidades descritas representam o escopo planejado e serão implementadas e validadas ao longo das próximas etapas.

1. Estrutura que vamos construir
cloud-content-ops/
├── .github/
│   └── workflows/
├── config/
├── docs/
├── scripts/
├── src/
├── templates/
├── tests/
├── logs/
├── .env.example
├── .gitignore
├── README.md
└── ROADMAP.md


Cada diretório terá uma responsabilidade específica:
Diretório	Responsabilidade
.github/workflows	Pipelines de automação
config	Configurações da aplicação
docs	Documentação técnica
scripts	Scripts PowerShell
src	Código-fonte Python
templates	Modelos de publicações
tests	Testes automatizados
logs	Registros locais de execução

2. Criando os diretórios
Abra o PowerShell:
cd D:\Projetos\cloud-content-ops


Execute:
$folders = @(
    ".github/workflows",
    "config",
    "docs",
    "scripts",
    "src",
    "templates",
    "tests",
    "logs"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Path $folder -Force
}


O que estamos aprendendo?
- $folders: variável contendo um array.
- foreach: estrutura de repetição.
- New-Item: criação de arquivos ou diretórios.
- -Force: permite executar novamente sem erros por diretórios existentes.
Esse é nosso primeiro exercício de automação da infraestrutura local do projeto.
3. Criando os arquivos iniciais
New-Item README.md -ItemType File
New-Item ROADMAP.md -ItemType File
New-Item .gitignore -ItemType File
New-Item .env.example -ItemType File


Abra o projeto no VS Code:
code .

4. Configurando o .gitignore
Vamos começar pela segurança do projeto.

O .gitignore impede que arquivos não rastreados correspondentes a essas regras sejam adicionados normalmente ao Git.

Isso será fundamental quando trabalharmos com o token da API do Buffer.

5. Criando o .env.example
Esse arquivo servirá como referência das variáveis de ambiente necessárias para executar o projeto.
