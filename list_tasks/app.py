import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tasks')

def handler(event, context):
    try:
        response = table.scan()  # Busca todas as tarefas
        items = response.get('Items', [])

        return {
            "statusCode": 200,
            "body": json.dumps(items)
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Erro ao listar tarefas"})
        }