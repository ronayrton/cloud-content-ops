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

## Funcionalidades

### Implementadas

- Leitura dinâmica dos laboratórios AWS.
- Validação de dados estruturados em JSON.
- Geração automática de conteúdo baseada em templates.
- Visualização prévia de publicações.
- Armazenamento de rascunhos em Markdown.
- Proteção contra sobrescrita de conteúdo.
- Aprovação humana (Human-in-the-Loop).
- Gerenciamento persistente de estados.
- Verificação de integridade com SHA-256.
- Revogação de aprovação.
- Interface de linha de comando (CLI).

### Em desenvolvimento

- Interface CLI centralizada.
- Automação com PowerShell.
- Sistema de logs.
- Testes automatizados.
- Modo de simulação (Dry Run).

### Planejadas

- Integração contínua com GitHub Actions.
- Integração com Buffer API.
- Agendamento de publicações no LinkedIn.
- Prevenção de publicações duplicadas.
- Dashboard operacional.
- Geração padronizada de artes.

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

## Jornada de desenvolvimento

O desenvolvimento do CloudContentOps é documentado
de forma incremental, registrando implementações,
decisões técnicas, testes, dificuldades e aprendizados.

Acompanhe a [Jornada de Desenvolvimento](docs/journey/README.md)
para conhecer todo o processo de construção da solução.

## Status

Projeto em desenvolvimento incremental. As funcionalidades descritas representam o escopo planejado e serão implementadas e validadas ao longo das próximas etapas.
ência das variáveis de ambiente necessárias para executar o projeto.
