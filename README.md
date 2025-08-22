pip install -r requirements.txt
docker run --name redis-server -p 6379:6379 -d redis
docker build -t fraud-detection-service .
kubectl apply -f deploy/kubernetes/deployment.yaml

# Fraud Detection Microservice

## Overview
This project is a Proof of Concept (PoC) for a real-time fraud detection microservice. It utilizes machine learning for fraud prediction, Redis for caching, and FastAPI for a scalable REST API. The architecture is designed for deployment in modern cloud environments and aligns with the Enhanced Fraud Detection Solution (EFDES) initiatives.

## Features
- **Real-Time Fraud Detection:** Sub-second transaction scoring using a pre-trained ML model.
- **Caching:** Redis integration for frequent transaction results.
- **Scalability:** Dockerized and Kubernetes-ready.
- **Observability:** Integrates with Prometheus and Grafana.
- **CI/CD:** Automated deployment via GitHub Actions.

## Prerequisites
- Python 3.9+
- Docker
- Redis (local or cloud)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/karthikvx/fraud-detection-poc.git
   cd fraud-detection-poc
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Redis (locally):**
   ```bash
   docker run --name redis-server -p 6379:6379 -d redis
   ```

## Running the Application

Start the FastAPI application:
```bash
python src/main.py
```
Access the API documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

## API Endpoints

- **POST `/detect_fraud/`**  
  Detect fraud in a transaction.
  **Request Example:**
  ```json
  {
    "user_id": 123,
    "amount": 150.0,
    "merchant": "Amazon",
    "timestamp": "2023-10-01T12:34:56"
  }
  ```
  **Response Example:**
  ```json
  {
    "is_fraud": false
  }
  ```

## Deployment

- **Build Docker image:**
  ```bash
  docker build -t fraud-detection-service .
  ```
- **Deploy to Kubernetes:**
  ```bash
  kubectl apply -f deploy/kubernetes/deployment.yaml
  kubectl apply -f deploy/kubernetes/service.yaml
  ```

## CI/CD

Automated builds and deployments are managed via GitHub Actions. Configure Docker Hub credentials as repository secrets.

## Testing

Run unit tests:
```bash
pytest tests/
```

## Documentation

- API documentation: `docs/api_docs.md`
- Architecture diagram: `docs/architecture.png` (if available)

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Contact

For questions or feedback, contact: karthikvx@gmail.com

