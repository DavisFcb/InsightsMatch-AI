from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.controllers import analytics_controller, opportunity_controller
from app.services.websocket_service import websocket_manager
from app.services.streaming_service import transaction_streaming_service
import uvicorn
from contextlib import asynccontextmanager


# Lifespan event handler for startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("🚀 Starting Real-Time Financial Dashboard API...")
    
    # Create database tables
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created")
    
    # Skip historical data generation and streaming - using real HQ/JHB data
    print("✅ Using real HQ and JHB Branch data")
    # await transaction_streaming_service.generate_initial_data(days=30)
    # transaction_streaming_service.start(websocket_manager=websocket_manager)
    
    yield
    
    # Shutdown
    print("🛑 Shutting down...")
    # transaction_streaming_service.stop()


app = FastAPI(
    title="Real-Time Financial Dashboard API",
    description="AI-powered analytics and alerting dashboard for SME financial monitoring",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS - allow all origins for hackathon demo
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(
    analytics_controller.router, 
    prefix="/api/v1", 
    tags=["Analytics"]
)
app.include_router(
    analytics_controller.router,
    prefix="/api/v1/fiance", 
    tags=["fiance"]
)
app.include_router(
    opportunity_controller.router,
    prefix="/api/v1",
    tags=["Opportunities"]
)


@app.get("/")
def read_root():
    return {
        "message": "Real-Time Financial Dashboard API",
        "version": "1.0.0",
        "status": "running",
        "features": [
            "Real-time transaction streaming",
            "AI-powered anomaly detection",
            "WebSocket alerts",
            "Cash flow analytics",
            "Dashboard statistics"
        ]
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "streaming_active": transaction_streaming_service.is_running,
        "websocket_connections": len(websocket_manager.active_connections)
    }


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time updates.
    Streams transactions and alerts to connected clients.
    """
    await websocket_manager.connect(websocket)
    
    try:
        # Send welcome message
        await websocket.send_json({
            "type": "connection",
            "message": "Connected to Real-Time Financial Dashboard",
            "timestamp": str(datetime.utcnow())
        })
        
        # Keep connection alive
        while True:
            # Receive messages from client (e.g., subscription preferences)
            data = await websocket.receive_text()
            
            # Echo back or handle commands
            await websocket.send_json({
                "type": "echo",
                "data": data
            })
            
    except WebSocketDisconnect:
        websocket_manager.disconnect(websocket)
        print("Client disconnected")
    except Exception as e:
        print(f"WebSocket error: {e}")
        websocket_manager.disconnect(websocket)


if __name__ == "__main__":
    from datetime import datetime
    uvicorn.run(app, host="127.0.0.1", port=8000)