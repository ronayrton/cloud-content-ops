# Aula 01 — Preparação do Ambiente

## Status

Concluída.

## Objetivo

Preparar o ambiente de desenvolvimento e estabelecer a separação entre o projeto de laboratórios AWS e a solução responsável pela automação de conteúdo.

## Contexto

A iniciativa 100 Days of Cloud AWS exige a documentação recorrente de laboratórios e a preparação de publicações para o LinkedIn.

Para reduzir atividades repetitivas, foi proposta a criação de uma ferramenta independente denominada CloudContentOps.

## Arquitetura inicial

| Repositório | Responsabilidade |
|---|---|
| 100-days-of-cloud-aws | Documentação dos laboratórios AWS |
| cloud-content-ops | Automação e processamento de conteúdo |

## Ambiente de desenvolvimento

- Windows.
- PowerShell.
- Python.
- Git.
- GitHub.
- Visual Studio Code.
- AWS CLI.

## Procedimentos

- Criação dos repositórios.
- Clonagem para o ambiente local.
- Verificação das ferramentas.
- Validação da configuração dos repositórios remotos.

## Comandos de referência

```powershell
git clone https://github.com/ronayrton/100-days-of-cloud-aws.git

git clone https://github.com/ronayrton/cloud-content-ops.git

git --version

python --version

$PSVersionTable.PSVersion

aws --version

code --version

git status

git remote -v
```

## Decisões técnicas

A automação foi separada do repositório de laboratórios para permitir sua reutilização em outros projetos.

Inicialmente, não serão utilizados servidores, bancos de dados ou infraestrutura dedicada.

## Conhecimentos aplicados

- Separação de responsabilidades.
- Organização de projetos.
- Versionamento distribuído.
- Preparação de ambiente de desenvolvimento.

## Resultado

Ambiente local preparado e repositórios disponíveis para desenvolvimento.

---

[Voltar para a jornada](README.md)