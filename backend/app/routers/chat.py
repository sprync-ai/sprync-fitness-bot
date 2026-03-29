"""Chat API endpoints."""

from typing import Optional
from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest, ChatResponse, ExercisesResponse, PlansResponse
from app.services.chat_engine import ChatEngine
from app.services.exercises import ExerciseDatabase
from app.services.workout import WorkoutPlanGenerator

router = APIRouter(prefix="/api", tags=["chat"])
chat_engine = ChatEngine()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Process user message and return AI response with conversation state.

    Args:
        request: Chat request containing user message and optional session ID

    Returns:
        ChatResponse with assistant message, state, profile, and history
    """
    try:
        response = chat_engine.process_message(request.message, request.session_id)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing message: {str(e)}")


@router.get("/exercises", response_model=ExercisesResponse)
async def get_exercises(
    muscle_group: Optional[str] = None,
    level: Optional[str] = None,
    equipment: Optional[str] = None,
    search: Optional[str] = None,
) -> ExercisesResponse:
    """
    Get filtered list of exercises.

    Args:
        muscle_group: Filter by muscle group (e.g., 'chest', 'legs')
        level: Filter by difficulty level ('beginner', 'intermediate', 'advanced')
        equipment: Filter by equipment needed
        search: Search exercises by name or muscle group

    Returns:
        ExercisesResponse with filtered exercises and metadata
    """
    try:
        if search:
            exercises = ExerciseDatabase.search_exercises(search)
        elif muscle_group:
            exercises = ExerciseDatabase.get_exercises_by_muscle(muscle_group)
        elif level:
            exercises = ExerciseDatabase.get_exercises_by_level(level)
        elif equipment:
            exercises = ExerciseDatabase.get_exercises_by_equipment(equipment)
        else:
            exercises = ExerciseDatabase.get_all_exercises()

        return ExercisesResponse(
            exercises=exercises,
            total=len(exercises),
            filters={"muscle_group": muscle_group, "level": level, "equipment": equipment},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving exercises: {str(e)}")


@router.get("/health")
async def health_check() -> dict:
    """
    Health check endpoint.

    Returns:
        Status dictionary
    """
    return {"status": "healthy", "service": "Sprync AI Fitness Bot"}


@router.post("/session/{session_id}/reset")
async def reset_session(session_id: str) -> dict:
    """
    Reset a conversation session.

    Args:
        session_id: Session ID to reset

    Returns:
        Confirmation message
    """
    try:
        if session_id in chat_engine.sessions:
            del chat_engine.sessions[session_id]
        return {"status": "success", "message": "Session reset successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error resetting session: {str(e)}")


@router.get("/sessions/{session_id}/history")
async def get_session_history(session_id: str) -> dict:
    """
    Get conversation history for a session.

    Args:
        session_id: Session ID

    Returns:
        Session data with conversation history
    """
    try:
        if session_id not in chat_engine.sessions:
            raise HTTPException(status_code=404, detail="Session not found")

        session = chat_engine.sessions[session_id]
        return session.to_dict()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving session: {str(e)}")
