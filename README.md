# TripPlanner — AI Travel Planner

## About the Project

I built TripPlanner because I wanted to organize my next vacation without having to spend hours researching destinations, activities, transportation and accommodation across different websites.

I thought it would be interesting to build an application that could generate a personalized itinerary based on my budget, interests and travel dates.

As a Software Engineering student interested in artificial intelligence, I also wanted to use this project as an opportunity to learn more about AI agents, RAG, LLM integration and how to build a complete AI-powered application from scratch.

## Features

- Generate personalized travel itineraries using AI.
- Customize trips based on budget, destination, dates and interests.
- Get daily activities and estimated travel expenses.
- Retrieve destination information and weather forecasts.
- Use semantic search to retrieve relevant travel information.
- Analyze travel budgets using an MCP tool.
- View a sample itinerary without making an AI request.
- Generate itineraries without creating an account.

## Technologies Used

| Category | Technologies |
|---|---|
| Frontend | React, TypeScript, Tailwind CSS, Vite |
| Backend | Python, FastAPI, Pydantic |
| AI | LangChain, LangGraph, Groq, GPT-OSS |
| RAG | Qdrant, Hugging Face, FastEmbed |
| Database | PostgreSQL, SQLAlchemy, Alembic |
| Tool Integration | Model Context Protocol (MCP) |
| Authentication | JWT, Argon2 |
| External APIs | Open-Meteo, Wikipedia |
| Testing | Pytest, DeepEval |
| DevOps | Docker, Docker Compose, GitHub Actions, Nginx |
| Code Quality | Ruff, ESLint |

## How It Works

The application uses a multi-agent workflow built with LangGraph. Each agent is responsible for a different part of the travel planning process.

### Research Agent

Collects information about the destination using external APIs and retrieves relevant documents from the vector database.

### Planning Agent

Uses an LLM through Groq to generate a personalized daily itinerary based on the user's preferences and the information collected by the research agent.

### Validation Agent

Checks the generated itinerary for inconsistencies, incorrect calculations and potential budget issues.

### Budget Analysis

Uses an MCP server to calculate total expenses, remaining budget and estimated costs per traveler.

## Architecture

```mermaid
flowchart TD
    U[User] --> F[React Frontend]
    F --> A[FastAPI Backend]
    A --> W[LangGraph Workflow]
    A --> DB[(PostgreSQL)]

    W --> R[Research Agent]
    API[External APIs] --> R
    V[(Qdrant)] --> R
    E[Hugging Face Embeddings] --> V

    R --> P[Planning Agent]
    P <--> L[Groq LLM]
    P --> VA[Validation Agent]
    VA --> B[Budget Analysis]
    B <--> M[MCP Server]
    B --> O[Generated Itinerary]
    O --> A
```

## Retrieval-Augmented Generation (RAG)

I implemented RAG to provide the AI with additional travel information instead of relying entirely on the LLM's existing knowledge.

The RAG pipeline uses:

- BAAI/bge-small-en-v1.5 embedding model
- 384-dimensional vector embeddings
- Qdrant vector database
- Cosine similarity search
- Metadata filtering
- Context injection into LLM prompts

The knowledge base contains a small collection of destination-specific information and general travel advice.

## Model Context Protocol (MCP)

I wanted to explore how AI applications can interact with external tools using MCP.

For this project, I built an MCP server that handles budget calculations, including:

- Total estimated expenses
- Remaining budget
- Budget utilization
- Cost per traveler
- Daily cost per traveler

This separates deterministic calculations from LLM-generated content.

## AI Evaluation

I integrated DeepEval to evaluate the quality of generated itineraries.

The evaluation pipeline measures:

- Itinerary relevance
- Context grounding
- Destination accuracy
- Budget handling
- Structural consistency

I also implemented deterministic checks to validate the itinerary structure and financial calculations.

Evaluation results can vary between runs, and AI-generated prices are not always accurate.

## Testing and CI

The backend currently has:

- 82 automated tests
- Approximately 85% code coverage
- API endpoint tests
- Authentication and authorization tests
- Database integration tests
- RAG tests
- MCP integration tests
- External API tests

I configured GitHub Actions to automatically run backend tests, database migrations, linting and frontend production builds.

## Running the Project Locally

### Prerequisites

- Docker and Docker Compose
- Git
- Groq API key

### 1. Configure Environment Variables

```bash
cp .env.example .env
cp backend/.env.example backend/.env
```

Update the environment files with your database configuration, JWT secret and Groq API key.

To generate a JWT secret:

```bash
openssl rand -hex 32
```

### 2. Start the Application

```bash
docker compose up -d --build
```

### 3. Initialize the Knowledge Base

```bash
docker compose exec backend python -m scripts.seed_knowledge
```

### 4. Access the Application

- Frontend: http://localhost:8080
- API documentation: http://localhost:8000/docs
- Health endpoint: http://localhost:8000/api/v1/health

### 5. Stop the Application

```bash
docker compose down
```

## Project Structure

```text
trip-planner/
├── .github/
│   └── workflows/
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── integrations/
│   │   ├── mcp_tools/
│   │   ├── models/
│   │   ├── rag/
│   │   ├── repositories/
│   │   ├── schemas/
│   │   └── services/
│   ├── alembic/
│   ├── data/
│   ├── evaluation/
│   ├── scripts/
│   ├── tests/
│   └── Dockerfile
├── frontend/
│   ├── src/
│   └── Dockerfile
├── docs/
├── docker-compose.yml
└── README.md
```

## What I Learned

Through this project, I gained practical experience with:

- Building multi-agent AI workflows using LangGraph.
- Integrating LLMs into a full-stack application.
- Implementing RAG with embeddings and vector databases.
- Building and integrating MCP tools.
- Handling structured AI responses, validation and retries.
- Evaluating LLM-generated content using DeepEval.
- Developing REST APIs with FastAPI.
- Managing database migrations and authentication.
- Writing automated tests and configuring CI pipelines.
- Containerizing a full-stack application using Docker.

One of the main challenges was making AI-generated responses reliable. I encountered issues with invalid structured outputs, API rate limits and inconsistent budget estimates. To address these issues, I implemented JSON validation, retry mechanisms, deterministic calculations and application-level rate limiting.

## Current Limitations

- Travel expenses are estimates rather than verified prices.
- The application does not book flights or hotels.
- Weather forecasts are limited by external API availability.
- Live AI generation depends on Groq API quotas.
- Itineraries are currently limited to seven days.
- Authentication is implemented at the backend level but is not exposed in the public interface.

## Future Improvements

- Integration with real flight and hotel pricing APIs.
- More destinations in the RAG knowledge base.
- Improved AI evaluation and itinerary accuracy.
- Interactive maps for recommended activities.
- Exporting itineraries as PDF documents.
