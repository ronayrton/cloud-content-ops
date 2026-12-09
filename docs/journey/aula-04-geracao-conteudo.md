# Aula 04 — Geração automática de conteúdo

| Informação | Detalhes |
|---|---|
| Projeto | CloudContentOps |
| Fase | Automação local |
| Status | Concluída |
| Data de conclusão | 09/12/2026 |
| Tecnologias | Python, JSON, PowerShell e Git |
| Dependências externas | Nenhuma |

## 1. Objetivo

Implementar um mecanismo automatizado de geração de conteúdo para o LinkedIn, utilizando os dados estruturados dos laboratórios do projeto 100 Days of Cloud AWS.

## 2. Contexto

A documentação dos laboratórios é mantida em um repositório independente. O CloudContentOps consome essas informações, valida os dados e gera publicações padronizadas, reduzindo o trabalho manual e mantendo a consistência do conteúdo.

## 3. Arquitetura

```mermaid
flowchart TD
    A[Repositorio AWS - lab.json] --> B[lab_reader.py]
    B --> C[validator.py]
    C --> D{Dados validos?}
    D -->|Nao| E[Interromper execucao]
    D -->|Sim| F[content_generator.py]
    G[linkedin_post.txt] --> F
    F --> H{Modo preview?}
    H -->|Sim| I[Exibir no terminal]
    H -->|Nao| J[Salvar rascunho]
    J --> K[Aguardar revisao humana]
```

## 4. Funcionalidades implementadas

- Leitura dinâmica dos 100 laboratórios.
- Recebimento de argumentos pela linha de comando.
- Validação dos campos obrigatórios.
- Validação da versão do schema JSON.
- Verificação do status de conclusão do laboratório.
- Geração de conteúdo baseada em templates.
- Formatação automática de competências e hashtags.
- Visualização prévia sem gravação de arquivos.
- Armazenamento de rascunhos em Markdown.
- Proteção contra sobrescrita.
- Tratamento de erros e códigos de saída.

## 5. Arquivos implementados

| Arquivo | Responsabilidade |
|---|---|
| `src/lab_reader.py` | Leitura dinâmica dos laboratórios |
| `src/validator.py` | Validação dos dados |
| `src/content_generator.py` | Geração e armazenamento do conteúdo |
| `templates/linkedin_post.txt` | Modelo reutilizável de publicação |
| `drafts/day-001.md` | Primeiro rascunho gerado |

## 6. Decisões técnicas

### Arquitetura modular

As responsabilidades foram separadas em módulos independentes, facilitando manutenção, reutilização e testes.

### Template-based Generation

A geração de conteúdo utiliza um template externo, permitindo alterações no formato das publicações sem modificar a lógica principal.

### Proteção contra sobrescrita

Foi utilizado o modo de abertura exclusiva `x` do Python, evitando a substituição acidental de rascunhos existentes.

### Preview Mode

O parâmetro `--preview` permite visualizar o conteúdo sem criar arquivos.

### Data Contract

A estrutura JSON estabelece um contrato de dados entre o repositório de laboratórios AWS e o CloudContentOps.

## 7. Comandos utilizados

### Consultar laboratório

```powershell
python src/lab_reader.py --day 1
```

### Consultar ajuda

```powershell
python src/lab_reader.py --help
```

### Visualizar publicação

```powershell
python src/content_generator.py --day 1 --preview
```

### Gerar rascunho

```powershell
python src/content_generator.py --day 1
```

### Verificar código de saída

```powershell
$LASTEXITCODE
```

## 8. Testes e validações

### Leitor JSON

| Teste | Resultado |
|---|---|
| Laboratório existente | Aprovado |
| Laboratório inexistente | Aprovado |
| Dia inválido | Aprovado |
| Menu de ajuda | Aprovado |

### Validador

| Teste | Resultado |
|---|---|
| Laboratório válido | Aprovado |
| Laboratório não concluído | Aprovado |
| Dia inválido | Aprovado |
| Objetivo vazio | Aprovado |
| Lista de competências vazia | Aprovado |

### Gerador de conteúdo

| Teste | Resultado |
|---|---|
| Geração de preview | Aprovado |
| Preview sem gravação | Aprovado |
| Criação do rascunho | Aprovado |
| Conferência do conteúdo | Aprovado |
| Proteção contra sobrescrita | Aprovado |
| Laboratório inexistente | Aprovado |
| Dia inválido | Aprovado |
| Código de saída de erro | Aprovado |

## 9. Troubleshooting

### Incidente 01 — Alterações locais impedindo sincronização

**Problema:** execução do `git pull --rebase` bloqueada por alterações não versionadas no ROADMAP.md.

**Diagnóstico:** existência de modificações locais pendentes.

**Solução:** versionamento das alterações e sincronização do repositório.

**Aprendizado:** verificar o estado do repositório antes de iniciar uma nova etapa.

### Incidente 02 — Componentes não implementados

**Problema:** tentativa de executar o gerador de conteúdo resultou em erro de arquivo inexistente.

**Diagnóstico:** a documentação da Aula 04 havia sido iniciada, mas os componentes ainda não estavam implementados.

**Solução:** recuperação da implementação por etapas, verificando os arquivos existentes e executando testes funcionais.

**Melhoria de processo:** adoção da Definition of Done como critério obrigatório de conclusão das próximas aulas.

## 10. Segurança e boas práticas

- Nenhuma credencial necessária para geração local.
- Separação entre dados e lógica de processamento.
- Validação antes da geração de conteúdo.
- Proteção contra sobrescrita de rascunhos.
- Revisão humana antes de futuras publicações.
- Nenhuma publicação automática realizada.

## 11. Competências desenvolvidas

- Python CLI
- Argument Parsing
- JSON Data Validation
- Modular Architecture
- Template-based Generation
- File Handling
- Error Handling
- Exit Codes
- Troubleshooting
- Git Workflow
- Technical Documentation

## 12. Limitações atuais

- Dependência dos repositórios locais.
- Ausência de testes automatizados.
- Ausência de logs persistentes.
- Ausência de controle persistente de aprovação.
- Integração com Buffer ainda não implementada.

## 13. Resultado

O CloudContentOps tornou-se capaz de consumir, validar e transformar os dados dos laboratórios AWS em rascunhos de publicações padronizadas para o LinkedIn.

O primeiro rascunho foi gerado e validado com sucesso.

## 14. Próxima etapa

Aula 05 — Sistema de aprovação e controle de publicações.

Implementar um fluxo de aprovação humana, persistência de estados e verificação de integridade do conteúdo.