import boto3

def get_latest_readings(device_id, sensor_type, limit=10):
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    table = dynamodb.Table('sensor-data')
    pk = f"{device_id}#{sensor_type}"
    response = table.query(
        KeyConditionExpression='pk = :pk',
        ExpressionAttributeValues={':pk': pk},
        ScanIndexForward=False,
        Limit=limit
    )
    return response.get('Items', [])

if __name__ == "__main__":
    items = get_latest_readings('10000000a6485bf1', 'temperature', 2)
    print(items)