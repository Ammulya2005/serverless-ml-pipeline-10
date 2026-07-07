import json
import os
import uuid
import joblib
import boto3

# Initialize S3 client
s3 = boto3.client("s3")

# Replace this with your S3 bucket name later
BUCKET_NAME = "ammu-serverless-ml-pipeline-10"

# Load the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), "model", "model.pkl")
model = joblib.load(MODEL_PATH)


def lambda_handler(event, context):
    try:
        # Read request body from API Gateway
        body = json.loads(event["body"])

        features = [[
            body["sepal_length"],
            body["sepal_width"],
            body["petal_length"],
            body["petal_width"]
        ]]

        prediction = int(model.predict(features)[0])

        labels = {
            0: "Setosa",
            1: "Versicolor",
            2: "Virginica"
        }

        result = {
            "prediction": prediction,
            "flower_name": labels[prediction]
        }

        filename = f"prediction-{uuid.uuid4()}.json"

        # Save prediction to S3
        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=filename,
            Body=json.dumps(result),
            ContentType="application/json"
        )

        return {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Prediction successful",
                "prediction": prediction,
                "flower_name": labels[prediction],
                "saved_file": filename
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }