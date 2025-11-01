import pickle
import json

# Load the model
filename = 'iris_model.sav'
model = pickle.load(open(filename, 'rb'))

def predict(features):
    return model.predict(features).tolist()

def lambda_handler(event, context):
    # Handle different invocation shapes:
    # - API Gateway proxy integration: event['body'] is a JSON string (or dict)
    # - Direct invocation: event may already contain 'values'
    try:
        # Safely get body if present
        body = None
        if isinstance(event, dict):
            body = event.get('body')

        if body is None:
            data = event if isinstance(event, dict) else {}
        else:
            # body can be a JSON string or a dict
            if isinstance(body, str):
                data = json.loads(body)
            else:
                data = body

        values = data.get('values')
        if values is None:
            return {
                'statusCode': 400,
                'body': json.dumps({'error': "Missing 'values' in request body"})
            }

        preds = predict(values)
        return {
            'statusCode': 200,
            'body': json.dumps({'predictions': preds})
        }
    except Exception as e:
        # Return error info (safe to expose during development)
        return {
            'statusCode': 500,
            'body': json.dumps({'error': str(e)})
        }
