# Aula 05 — Sistema de aprovação e controle de publicações

| Informação | Detalhes |
|---|---|
| Projeto | CloudContentOps |
| Fase | Automação local |
| Status | Concluída |
| Data de conclusão | 09/12/2026 |
| Tecnologias | Python, JSON, SHA-256, PowerShell e Git |
| Ambiente de desenvolvimento | Visual Studio Code |
| Dependências externas | Nenhuma |

## 1. Objetivo

Implementar um mecanismo de aprovação humana das publicações geradas pelo CloudContentOps, garantindo que o conteúdo seja revisado antes de futuras operações de agendamento e publicação.

## 2. Contexto

Após a implementação da geração automática de conteúdo, tornou-se necessário estabelecer um controle operacional das publicações.

A solução utiliza o conceito de Human-in-the-Loop (HITL), permitindo que o operador revise, aprove ou revogue uma publicação antes de encaminhá-la para serviços externos.

## 3. Arquitetura

```mermaid
flowchart TD
    A[Laboratorio AWS] --> B[Validacao JSON]
    B --> C[Geracao de conteudo]
    C --> D[Rascunho Markdown]
    D --> E[Publication Manager]
    E --> F[Revisao humana]
    F --> G{Aprovado?}
    G -->|Nao| D
    G -->|Sim| H[Calcular SHA-256]
    H --> I[Persistir estado JSON]
    I --> J{Conteudo integro?}
    J -->|Nao| D
    J -->|Sim| K[Publicacao aprovada]
    K -.-> L[Buffer API - Futuro]
```

## 4. Funcionalidades implementadas

- Gerenciamento de estados das publicações.
- Persistência local em JSON.
- Visualização de rascunhos.
- Aprovação humana pelo terminal.
- Cancelamento de aprovação.
- Revogação de aprovação.
- Verificação de integridade utilizando SHA-256.
- Registro de data e hora em UTC.
- Proteção contra aprovações duplicadas.
- Detecção de alterações no conteúdo aprovado.
- Substituição do arquivo de estado por arquivo temporário.
- Interface CLI baseada em ações e argumentos.
- Tratamento de erros.

## 5. Arquivos implementados

| Arquivo | Responsabilidade |
|---|---|
| `src/publication_manager.py` | Gerenciamento das publicações |
| `data/.gitkeep` | Preservação da estrutura de diretórios |
| `data/publications.json` | Estado operacional local |
| `data/publications.json.tmp` | Arquivo temporário durante a gravação |
| `.gitignore` | Exclusão dos arquivos de estado do versionamento |

## 6. Ciclo de vida das publicações

| Estado | Descrição | Implementação |
|---|---|---|
| pending | Rascunho ainda não gerado | Implementado |
| draft | Rascunho aguardando aprovação | Implementado |
| approved | Conteúdo aprovado e íntegro | Implementado |
| scheduled | Publicação agendada | Planejado |
| published | Publicação realizada | Planejado |

## 7. Decisões técnicas

### Human-in-the-Loop

A aprovação exige confirmação explícita do operador, utilizando a palavra APROVAR.

### Persistência local

Os estados operacionais são armazenados em JSON, sem necessidade de banco de dados ou serviços externos nesta fase.

### Estado derivado

O estado efetivo da publicação considera a existência do rascunho, o registro de aprovação e a correspondência do hash do conteúdo.

### Integridade SHA-256

O hash do texto aprovado é armazenado para comparação com o conteúdo atual do rascunho.

Alterações que modifiquem o hash fazem com que o estado efetivo retorne para draft.

### Atomic File Replacement

A gravação do estado utiliza um arquivo temporário, posteriormente substituindo o arquivo definitivo, reduzindo o risco de gravações incompletas.

### Idempotência

Uma publicação cujo conteúdo já esteja aprovado não recebe uma nova aprovação desnecessariamente.

### Padronização temporal

Os registros de aprovação utilizam UTC e o formato ISO 8601.

### Separação de responsabilidades

O repositório AWS mantém os dados dos laboratórios, enquanto o CloudContentOps controla os estados operacionais das publicações.

## 8. Comandos utilizados

### Consultar ajuda

```powershell
python src/publication_manager.py --help
```

### Consultar estado

```powershell
python src/publication_manager.py status --day 1
```

### Visualizar rascunho

```powershell
python src/publication_manager.py preview --day 1
```

### Aprovar publicação

```powershell
python src/publication_manager.py approve --day 1
```

### Revogar aprovação

```powershell
python src/publication_manager.py revoke --day 1
```

### Consultar estado persistido

```powershell
Get-Content data/publications.json
```

### Verificar proteção no Git

```powershell
git check-ignore data/publications.json
```

## 9. Testes e validações

### Persistência e integridade

| Teste | Resultado |
|---|---|
| Validação de sintaxe | Aprovado |
| Carregamento do estado inicial | Aprovado |
| Localização do rascunho | Aprovado |
| Geração do hash SHA-256 | Aprovado |
| Comparação de hashes diferentes | Aprovado |
| Persistência do estado | Aprovado |
| Proteção do arquivo no Git | Aprovado |

### Gerenciamento de publicações

| Teste | Resultado |
|---|---|
| Sintaxe e menu de ajuda | Aprovado |
| Consulta do estado inicial | Aprovado |
| Visualização do rascunho | Aprovado |
| Cancelamento de aprovação | Aprovado |
| Aprovação humana | Aprovado |
| Persistência em JSON | Aprovado |
| Proteção contra aprovação duplicada | Aprovado |
| Detecção de alteração do conteúdo | Aprovado |
| Revogação de aprovação | Aprovado |
| Tratamento de erros | Aprovado |
| Restauração e aprovação definitiva | Aprovado |
| Proteção do estado local no Git | Aprovado |

## 10. Troubleshooting

Nenhum incidente bloqueante foi identificado durante os testes funcionais desta aula.

O comportamento de invalidação da aprovação após alteração do conteúdo foi verificado intencionalmente como parte dos testes de integridade.

## 11. Segurança e boas práticas

- Aprovação humana explícita.
- Verificação de integridade do conteúdo.
- Separação entre código e estado operacional.
- Exclusão dos arquivos de estado do versionamento.
- Validação dos laboratórios antes da aprovação.
- Nenhuma comunicação com serviços externos.
- Nenhuma publicação automática realizada.

## 12. Competências desenvolvidas

- Human-in-the-Loop
- State Management
- JSON Persistence
- SHA-256 Hashing
- Content Integrity
- Atomic File Replacement
- Idempotency
- UTC Timestamps
- Python CLI
- Argument Parsing
- Error Handling
- Functional Testing
- Technical Documentation

## 13. Limitações atuais

- Estado operacional armazenado exclusivamente no ambiente local.
- Ausência de controle de concorrência entre processos.
- Ausência de histórico permanente de aprovações.
- Ausência de autenticação individual dos operadores.
- O hash não protege contra manipulação intencional do próprio arquivo de estado.
- A restauração do texto originalmente aprovado pode restabelecer a validade da aprovação.
- Campos legados de publicação no JSON dos laboratórios mantidos temporariamente por compatibilidade.
- Integração com Buffer ainda não implementada.
- Testes automatizados ainda pendentes.

## 14. Resultado

O CloudContentOps passou a contar com um fluxo funcional de aprovação humana, controle persistente de estados e verificação de integridade das publicações.

O Day 01 foi utilizado para validar o ciclo completo de visualização, aprovação, alteração, revogação e nova aprovação.

## 15. Próxima etapa

Aula 06 — Interface CLI centralizada e automação com PowerShell.

Implementar um ponto de entrada unificado para acessar as funcionalidades desenvolvidas, reduzindo a necessidade de executar individualmente os scripts Python.