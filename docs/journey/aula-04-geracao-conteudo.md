# Aula 04 — Geração Automática de Conteúdo

## Status

Implementação proposta — aguardando confirmação dos testes.

## Objetivo

Transformar os dados estruturados dos laboratórios AWS em rascunhos de publicações para o LinkedIn.

## Arquitetura

```mermaid
flowchart TD
    A[lab.json] --> B[Lab Reader]
    B --> C[Validator]
    C --> D{Dados válidos?}
    D -->|Não| E[Mensagem de erro]
    D -->|Sim| F[Content Generator]
    G[LinkedIn Template] --> F
    F --> H[Rascunho]
    H --> I[Revisão humana]
```

## Componentes

| Arquivo | Responsabilidade |
|---|---|
| lab_reader.py | Localizar e carregar laboratórios |
| validator.py | Validar os dados obrigatórios |
| content_generator.py | Processar dados e gerar conteúdo |
| linkedin_post.txt | Template de publicação |
| drafts/ | Armazenar os rascunhos |

## Código-fonte

- [Lab Reader](../../src/lab_reader.py)
- [Validator](../../src/validator.py)
- [Content Generator](../../src/content_generator.py)
- [LinkedIn Template](../../templates/linkedin_post.txt)

## Funcionalidades propostas

- Leitura dinâmica dos 100 desafios.
- Recebimento de parâmetros pelo terminal.
- Validação de campos obrigatórios.
- Validação do status do laboratório.
- Geração de conteúdo baseada em templates.
- Modo de visualização.
- Armazenamento de rascunhos.
- Proteção contra sobrescrita.
- Tratamento de exceções.

## Decisões técnicas

A geração de conteúdo utiliza templates dinâmicos e bibliotecas nativas do Python.

Essa abordagem foi escolhida para reduzir custos, evitar dependências externas e manter a solução previsível.

A integração com inteligência artificial poderá ser adicionada posteriormente como funcionalidade opcional.

## Plano de testes

| Teste | Resultado esperado | Status |
|---|---|---|
| Consultar Day 01 | Dados exibidos | Pendente |
| Consultar laboratório inexistente | Erro tratado | Pendente |
| Consultar Day 101 | Número rejeitado | Pendente |
| Gerar preview | Conteúdo exibido sem salvar | Pendente |
| Gerar rascunho | Arquivo criado | Pendente |
| Gerar novamente | Sobrescrita impedida | Pendente |

## Comandos

```powershell
python src/lab_reader.py --day 1

python src/lab_reader.py --day 100

python src/lab_reader.py --day 101

python src/content_generator.py --day 1 --preview

python src/content_generator.py --day 1
```

## Conhecimentos aplicados

- Arquitetura modular.
- Separação de responsabilidades.
- Argparse.
- Manipulação de strings.
- Templates dinâmicos.
- Validação de dados.
- Tratamento de exceções.
- Manipulação segura de arquivos.
- Códigos de saída.

## Limitações

- Aprovação persistente ainda não implementada.
- Integração com Buffer ainda não implementada.
- Identificação automática do próximo desafio pendente.
- Logs estruturados pendentes.
- Testes automatizados pendentes.

## Próxima etapa

Implementar o fluxo de aprovação humana e o controle do ciclo de vida das publicações.

---

[Voltar para a jornada](README.md)