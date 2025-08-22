fraud-detection-poc/
│
├── README.md                  # Project overview and instructions
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Docker configuration
├── .github/                   # GitHub Actions workflows
│   └── workflows/
│       └── deploy.yml         # CI/CD pipeline
│
├── src/                       # Source code
│   ├── main.py                # FastAPI application entry point
│   ├── models/                # Machine learning models
│   │   └── fraud_detection_model.pkl  # Pre-trained model
│   ├── schemas.py             # Pydantic models for request/response validation
│   ├── utils/                 # Utility functions
│   │   └── caching.py         # Redis caching utilities
│
├── tests/                     # Test suite
│   ├── test_main.py           # Unit tests for the API
│   └── test_caching.py        # Unit tests for caching utilities
│
├── deploy/                    # Deployment configurations
│   ├── kubernetes/            # Kubernetes manifests
│   │   ├── deployment.yaml
│   │   └── service.yaml
│   └── docker-compose.yml     # Local development setup
│
└── docs/                      # Documentation
    ├── api_docs.md            # API documentation
    └── architecture.png       # System architecture diagram (optional)
