# Physical AI & Humanoid Robotics Textbook - Backend

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.src.api import chatbot_router
from backend.src.middleware.error_handler import error_handler

app = FastAPI(title="Physical AI Textbook Chatbot API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register error handler
app.add_exception_handler(Exception, error_handler)

# Include routers
app.include_router(chatbot_router.router)

@app.get("/")
def read_root():
    return {"message": "Physical AI & Humanoid Robotics Textbook Chatbot API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)