```markdown
# Projeto To-Do List Serverless (AWS Lambda + API Gateway + DynamoDB)

## Descrição

Este projeto demonstra uma API de To-Do List construída totalmente com arquitetura serverless na AWS. Ele utiliza funções Lambda (em Python), Amazon DynamoDB (banco NoSQL), API Gateway (expondo endpoints HTTP) e Lambda Layers para compartilhar código utilitário.

O sistema permite:

- Criar tarefas via requisição HTTP.
- Listar todas as tarefas registradas.
- Concluir (marcar como feita) uma tarefa.
- Processar eventos de alteração com DynamoDB Streams (inserção, modificação e remoção), para monitoramento e automação.

Ideal para aprendizado, portfólio ou como base para projetos serverless reais.

---

## Estrutura do Projeto

- **/create_task/**: Função Lambda para criar tarefas (POST /tasks)
- **/list_tasks/**: Função Lambda para listar tarefas (GET /tasks)
- **/complete_task/**: Função Lambda para concluir tarefa (POST /tasks/complete)
- **/process_stream/**: Função Lambda acionada por eventos do DynamoDB Stream
- **/layer/python/**: Código compartilhado (ex: validação de tarefas)
- **template.yaml**: Arquivo SAM que define toda a infraestrutura.

---

## Pré-requisitos

- Conta AWS com permissões para Lambda, DynamoDB, API Gateway e CloudFormation
- AWS CLI e AWS SAM CLI instalados e configurados
- Docker para testes locais (opcional, mas recomendado)

---


## Instruções para Deploy na AWS

1. **Build do projeto SAM**
```

sam build

```

2. **Deploy guiado**
```

sam deploy --guided

# Siga as instruções e guarde o endpoint gerado após o deploy

```

3. **Testar endpoints na AWS**
Use os endpoints que o SAM CLI retornar, por exemplo:

```

curl -X POST \
-H "Content-Type: application/json" \
-d '{"description":"Comprar leite"}' \
https://<api-id>.execute-api.<region>.amazonaws.com/Prod/tasks

```

Troque `<api-id>` e `<region>` pelos dados reais do seu deploy.

---

## Observações

- A exclusão da stack via `aws cloudformation delete-stack --stack-name todo-list-api` remove todos os recursos e dados do DynamoDB.
- Monitore logs e invocações pelo AWS CloudWatch.
- Edite o arquivo `template.yaml` para ajustar regras, políticas e configurações conforme o crescimento do projeto.

```

O arquivo já está em Markdown, pronto para documentação e publicação em seu repositório.[^11]
<span style="display:none">[^1][^10][^2][^3][^4][^5][^6][^7][^8][^9]</span>

<div align="center">⁂</div>

[^1]: https://euangoddard.github.io/clipboard2markdown/

[^2]: https://www.rich-text-to-markdown.com

[^3]: https://readme.so

[^4]: https://cloudconvert.com/md-converter

[^5]: https://stackoverflow.com/questions/37716189/how-do-i-convert-readme-md-to-github-styled-html

[^6]: https://www.makeareadme.com

[^7]: https://github.com/microsoft/markitdown

[^8]: https://markdownlivepreview.com

[^9]: https://dillinger.io

[^10]: https://mconverter.eu/convert/markdown/

[^11]: https://github.com/ackama/serverless-aws-template