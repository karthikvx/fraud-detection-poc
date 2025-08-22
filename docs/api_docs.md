
# Fraud Detection Microservice API Documentation

## Overview
This API provides real-time fraud detection for financial transactions. It uses a pre-trained machine learning model and Redis caching to deliver fast and accurate predictions.

## Base URL

http://localhost:8000



## Endpoints

### 1. **Detect Fraud**
**Endpoint**: `POST /detect_fraud/`  
**Description**: Evaluates a transaction for potential fraud using a machine learning model.  
**Request Body**:  
```json
{
    "user_id": 12345,
    "amount": 150.0,
    "merchant": "Amazon",
    "timestamp": "2023-10-01T14:30:00Z",
    "hour_of_day": 14
}

Fields:


user_id: Integer (User ID associated with the transaction)
amount: Float (Transaction amount)
merchant: String (Name of the merchant)
timestamp: String (ISO 8601 formatted timestamp)
hour_of_day: Integer (Hour of the day when the transaction occurred, 0-23)

Responses:


Success:
{
    "is_fraud": false
}
Model Not Loaded:
{
    "detail": "Model not loaded"
}
Status Code: 503 Service Unavailable

Example Usage:


curl -X POST "http://localhost:8000/detect_fraud/" \
-H "Content-Type: application/json" \
-d '{
    "user_id": 12345,
    "amount": 150.0,
    "merchant": "Amazon",
    "timestamp": "2023-10-01T14:30:00Z",
    "hour_of_day": 14
}'


2. Health Check

Endpoint: GET /health/

Description: Checks the health status of the API.

Response:


{
    "status": "healthy"
}

Example Usage:


curl -X GET "http://localhost:8000/health/"


Error Handling

422 Unprocessable Entity: Invalid request format or missing fields.
503 Service Unavailable: The ML model is not loaded or unavailable.


Caching

The API uses Redis to cache fraud detection results for 24 hours. If a transaction with the same user_id and timestamp is requested again within 24 hours, the cached result is returned immediately.



Rate Limits

No rate limits are currently enforced. For production use, consider implementing rate limiting based on your requirements.



Security

Ensure the API is deployed behind a secure gateway (e.g., OAuth2, API keys).
Sensitive data (e.g., user IDs) should be encrypted in transit and at rest.


Deployment

The API is containerized using Docker and can be deployed on Kubernetes or cloud platforms like Azure/GCP. Refer to the Deployment Guide for instructions.



Contact

For support or inquiries, contact:

Email: karthikvx@gmail.com

GitHub Issues: Fraud Detection Microservice

