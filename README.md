# Semantic News Search

This project is a cloud-native semantic search engine designed to ingest news data, generate vector embeddings, and allow for natural language queries to retrieve contextually relevant articles.

Unlike traditional keyword search, this application understands the intent behind a query by utilizing vector similarity search. The architecture is containerized using Docker and is designed for deployment on AWS (ECS Fargate) with a PostgreSQL (pgvector) backend.

---

## Architecture & Tech Stack

- **Language:** Python 3.9+  
- **Containerization:** Docker & Docker Compose  
- **Backend API:** FastAPI / Flask (located in `api/`)  
- **Database:** PostgreSQL with `pgvector` extension for vector similarity search  
- **Cloud Infrastructure:** AWS ECS (Fargate), ECR, and S3  
- **Machine Learning:** Vector embeddings generated via OpenAI API or HuggingFace transformers  

---

## Project Structure

- `api/` – Backend application logic and API endpoints  
- `data/` – Scripts and local storage for raw data ingestion  
- `docker-compose.yml` – Configuration for local service orchestration  
- `requirements.txt` – Python dependencies  
- `.env` – Environment configuration (excluded from version control)  

---

## Getting Started

Follow these steps to set up the project locally for development.

### 1. Clone the Repository

```bash
git clone https://github.com/amir-naderii/semantic-news-search.git
cd semantic-news-search
```

---

### 2. Environment Configuration

The application requires environment variables for database connections, cloud services, and ML APIs.

Create a `.env` file in the root directory and add the following (adjust values as needed):

```ini
# Database Configuration
DATABASE_URL=postgresql://user:password@db:5432/newsdb

# AWS Configuration
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key

# ML/AI API Keys
OPENAI_API_KEY=sk-your-openai-key

# Application Settings
PORT=8000
```

---

### 3. Running with Docker (Recommended)

To ensure a consistent development environment, use Docker Compose:

```bash
docker-compose up --build
```

The API will be available at:  
**http://localhost:8000**

---

### 4. Local Development (Without Docker)

If you prefer running the application directly:

#### Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\Activate
```

#### Install dependencies

```bash
pip install -r requirements.txt
```

#### Run the application

```bash
python api/main.py
```

---

## Usage

### Health Check

Verify that the service is running:

```http
GET /health
```

---

### Search

Submit a natural language query to retrieve relevant news articles:

```http
POST /search
```

**Request Body:**

```json
{
  "query": "Recent developments in renewable energy",
  "limit": 5
}
```

---

### Data Ingestion

Parse and vectorize new data:

```http
POST /vectorize_batch
```

---

## Deployment

This application is configured for deployment using **AWS Elastic Container Service (ECS)**.

Typical deployment steps:

1. Build the Docker image  
2. Push the image to AWS ECR  
3. Update the ECS Task Definition to use the latest image  
4. Ensure the Task Role has access to required AWS services (e.g., S3, Secrets Manager)

---

## License

This project is open-source and available under the **MIT License**.
