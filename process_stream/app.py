from util import valida_tarefa

def handler(event, context):
    for record in event['Records']:
        event_name = record['eventName']
        
        if event_name == 'INSERT':
            novo_item = record['dynamodb']['NewImage']
            dados = {
                "description": novo_item["description"]["S"]
            }
            try:
                valida_tarefa(dados)
                print("Nova tarefa válida registrada:", dados)
            except ValueError as e:
                print("Erro de validação em INSERT:", str(e))
        
        elif event_name == 'MODIFY':
            novo_item = record['dynamodb']['NewImage']
            antigo_item = record['dynamodb']['OldImage']
            dados_novo = {
                "description": novo_item["description"]["S"]
            }
            dados_antigo = {
                "description": antigo_item["description"]["S"]
            }
            try:
                valida_tarefa(dados_novo)
                print(f"Tarefa modificada de {dados_antigo} para {dados_novo}")
            except ValueError as e:
                print("Erro de validação em MODIFY:", str(e))
        
        elif event_name == 'REMOVE':
            removido_item = record['dynamodb']['OldImage']
            dados = {
                "description": removido_item["description"]["S"]
            }
            print("Tarefa removida:", dados)
    
    return {"statusCode": 200}
