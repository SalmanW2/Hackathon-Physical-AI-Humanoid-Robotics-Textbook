# Physical AI & Humanoid Robotics Textbook

This repository contains the implementation of a Physical AI & Humanoid Robotics textbook with an integrated AI RAG chatbot.

## Project Structure

```
backend/
├── src/
│   ├── api/             # FastAPI endpoints for chatbot
│   ├── services/        # Chatbot logic, vector store interaction
│   ├── models/          # Data models for chatbot requests/responses
│   ├── middleware/      # Middleware components
│   └── utils/           # Utility functions
├── tests/
│   ├── unit/
│   └── integration/
└── .env.example         # Example environment variables

frontend/
├── src/
│   ├── components/      # React components for chatbot UI
│   ├── pages/           # Docusaurus pages, including chatbot integration
│   ├── hooks/           # Custom React hooks
│   └── utils/           # Utility functions
├── docs/                # Textbook content
├── tests/
│   ├── unit/
│   └── e2e/
└── docusaurus.config.js # Docusaurus configuration
```

## Features

- Interactive textbook content covering Physical AI & Humanoid Robotics
- Embedded AI RAG Chatbot for contextual help
- ROS 2 simulation examples
- VLA Model demonstrations
- Secure API key management

## Setup

1. Clone the repository
2. Install backend dependencies: `cd backend && pip install -r requirements.txt`
3. Install frontend dependencies: `cd frontend && npm install`
4. Copy `.env.example` to `.env` and add your API keys
5. Start the backend: `cd backend && uvicorn src.main:app --reload`
6. Start the frontend: `cd frontend && npm start`

## Technologies Used

- Backend: Python 3.11+, FastAPI, FAISS
- Frontend: Docusaurus, React 18+
- Vector Store: FAISS
- AI APIs: OpenAI/Gemini