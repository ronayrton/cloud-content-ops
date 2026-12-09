# Aula 03 — Modelo de Dados e Integração JSON

## Status

Concluída.

## Objetivo

Estabelecer um contrato de dados entre os repositórios 100 Days of Cloud AWS e CloudContentOps.

## Projeto piloto

Day 01 — Create an EC2 Key Pair.

| Informação | Valor |
|---|---|
| Serviço | Amazon EC2 |
| Recurso | Key Pair |
| Tipo | RSA |
| Região | us-east-1 |
| Ferramenta | AWS CLI |
| Plataforma | KodeKloud |

## Arquitetura

```mermaid
flowchart LR
    A[Laboratório AWS] --> B[lab.json]
    B --> C[CloudContentOps]
    C --> D[lab_reader.py]
    D --> E[Terminal]
```

## Implementações

- Estruturação do repositório de laboratórios.
- Documentação técnica do Day 01.
- Criação do arquivo lab.json.
- Definição do contrato de dados.
- Implementação do leitor JSON em Python.
- Integração local entre os repositórios.

## Contrato de dados

O arquivo lab.json contém informações como:

- Versão do schema.
- Número do desafio.
- Serviço AWS.
- Objetivo.
- Recursos utilizados.
- Conhecimentos reforçados.
- Aprendizado.
- Status do laboratório.
- Status da publicação.

O status do laboratório foi separado do status da publicação, permitindo que os desafios sejam concluídos independentemente do agendamento no LinkedIn.

## Código implementado

[src/lab_reader.py](../../src/lab_reader.py)

## Testes realizados

```powershell
python src/lab_reader.py

python -m json.tool ..\100-days-of-cloud-aws\days\day-001\lab.json
```

## Troubleshooting — Git non-fast-forward

Durante o envio das alterações ao GitHub, foi apresentado o seguinte erro:

```text
! [rejected] main -> main (non-fast-forward)
error: failed to push some refs
```

### Diagnóstico

O histórico local estava divergente do histórico remoto.

### Solução

```powershell
git pull --rebase origin main

git push origin main
```

### Resultado

O histórico foi sincronizado e o push foi realizado com sucesso, sem necessidade de sobrescrever os commits remotos.

### Medida preventiva

Sincronizar o repositório antes de iniciar novas implementações e antes de realizar o push.

## Conhecimentos aplicados

- JSON e tipos de dados.
- Data Contract.
- Python.
- Manipulação de caminhos com pathlib.
- Leitura de arquivos.
- Integração entre projetos.
- Git Rebase.
- Troubleshooting de versionamento.

## Resultado

Primeira integração funcional entre os dois repositórios.

## Limitações identificadas

A implementação inicial estava restrita ao Day 01 e dependia de uma estrutura específica de diretórios locais.

Essas limitações motivaram a evolução do leitor na Aula 04.

---

[Voltar para a jornada](README.md)