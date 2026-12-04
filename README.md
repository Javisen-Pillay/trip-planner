# TripPlanner — AI Travel Planner

**Live Demo:** [Try TripPlanner](https://trip-planner-aoj.pages.dev)


## About

I built TripPlanner because I wanted an easier way to organize my next vacation without spending hours researching activities, destinations and travel costs.
I also wanted to gain hands-on experience with AI agents, RAG, LLMs and MCP by building a full-stack application.

## Features

- Personalized AI itineraries based on budget, dates and interests.
- Destination information and weather forecasts.
- RAG-based travel recommendations using semantic search.
- Budget analysis using an MCP server.
- Public demo with no account required.

## Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React, TypeScript, Tailwind CSS, Vite |
| Backend | Python, FastAPI, Pydantic |
| AI | LangChain, LangGraph, Groq, GPT-OSS |
| RAG | Qdrant, Hugging Face, FastEmbed |
| Database | PostgreSQL, SQLAlchemy, Alembic |
| Authentication | JWT, Argon2 |
| Tools | MCP, Open-Meteo, Wikipedia |
| Testing | Pytest, DeepEval |
| DevOps | Docker, GitHub Actions, Nginx |

## AI Workflow

The application uses LangGraph to coordinate four components:

1. **Research Agent:** Collects destination information from external APIs and the Qdrant knowledge base.
2. **Planning Agent:** Generates personalized itineraries using an LLM hosted by Groq.
3. **Validation Agent:** Checks itinerary consistency and estimated expenses.
4. **Budget Analysis:** Uses an MCP tool to calculate expenses and remaining budget.

## Architecture

```mermaid
flowchart TD
    U[User] --> F[React Frontend]
    F --> A[FastAPI Backend]
    A --> DB[(PostgreSQL)]
    A --> R[Research Agent]
    R <--> Q[(Qdrant)]
    R <--> API[External APIs]
    R --> P[Planning Agent]
    P <--> L[Groq LLM]
    P --> V[Validation Agent]
    V --> B[Budget Analysis]
    B <--> M[MCP Server]
    B --> O[Final Itinerary]
```

## Testing

- 82 automated backend tests.
- Approximately 85% backend code coverage.
- DeepEval for itinerary relevance and context grounding.
- GitHub Actions for automated testing, linting and builds.

## Running Locally

Requires Docker, Docker Compose and a Groq API key.

Clone the repository:

```bash
git clone https://github.com/Javisen-Pillay/trip-planner.git
cd trip-planner
```

Configure environment variables:

```bash
cp .env.example .env
cp backend/.env.example backend/.env
```

Set your database credentials, JWT secret and Groq API key.

Start the application:

```bash
docker compose up -d --build
docker compose exec backend python -m scripts.seed_knowledge
```

- Application: http://localhost:8080
- API documentation: http://localhost:8000/docs


## Limitations

Travel costs are AI-generated estimates, not verified prices. Live generation depends on Groq API limits, and itineraries are limited to seven days.
