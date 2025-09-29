import json
import boto3
import uuid
from util import valida_tarefa

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tasks')

def handler(event, context):
    try:
        body = json.loads(event["body"])
        valida_tarefa(body)  # Valida a descrição da tarefa

        task_id = str(uuid.uuid4())  # Gera um id único para a tarefa
        
        item = {
            "taskId": task_id,
            "description": body["description"],
            "status": "pendente",
            "createdAt": body.get("createdAt", "")  # Pode gerar a data aqui também caso queira
        }

        table.put_item(Item=item)  # Grava no DynamoDB

        return {
            "statusCode": 201,
            "body": json.dumps({"message": "Tarefa criada", "taskId": task_id})
        }
    except ValueError as e:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(e)})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Erro interno"})
        }
