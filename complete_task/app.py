import json
import boto3
from util import valida_tarefa

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tasks')

def handler(event, context):
    try:
        body = json.loads(event.get("body", "{}"))
        task_id = body.get("taskId")
        
        if not task_id:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "taskId é obrigatório"})
            }
        
        # Atualiza o status da tarefa para "concluída"
        response = table.update_item(
            Key={"taskId": task_id},
            UpdateExpression="set #s = :status",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={":status": "concluída"},
            ConditionExpression="attribute_exists(taskId)",
            ReturnValues="ALL_NEW"
        )
        
        item_atualizado = response.get("Attributes", {})
        
        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Tarefa concluída com sucesso",
                "tarefa": item_atualizado
            })
        }
    except dynamodb.meta.client.exceptions.ConditionalCheckFailedException:
        return {
            "statusCode": 404,
            "body": json.dumps({"error": "Tarefa não encontrada"})
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Erro interno"})
        }
