import boto3

def main():
    dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
    table = dynamodb.Table('sensor-data')
    response = table.scan()
    items = response.get('Items', [])
    print(items)

if __name__ == "__main__":
    main()
