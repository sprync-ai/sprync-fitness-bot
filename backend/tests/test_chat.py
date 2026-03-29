"""Tests for chat functionality."""

import pytest
from app.services.chat_engine import ChatEngine, ConversationSession
from app.models.schemas import ConversationStateEnum, GoalEnum, LevelEnum, EquipmentEnum


@pytest.fixture
def chat_engine() -> ChatEngine:
    """Create a chat engine instance."""
    return ChatEngine()


def test_session_creation(chat_engine: ChatEngine) -> None:
    """Test creating a new conversation session."""
    session = chat_engine.get_or_create_session()
    assert session.session_id is not None
    assert session.current_state == ConversationStateEnum.GREETING


def test_greeting_flow(chat_engine: ChatEngine) -> None:
    """Test initial greeting message."""
    response = chat_engine.process_message("Hi there!")
    assert response.current_state == ConversationStateEnum.ASSESS_GOAL
    assert "Welcome" in response.assistant_message
    assert len(response.suggested_responses) > 0


def test_goal_assessment(chat_engine: ChatEngine) -> None:
    """Test goal assessment flow."""
    chat_engine.process_message("Hi")
    response = chat_engine.process_message("I want to lose weight")
    assert response.current_state == ConversationStateEnum.ASSESS_LEVEL
    assert response.user_profile.goal == GoalEnum.WEIGHT_LOSS


def test_level_assessment(chat_engine: ChatEngine) -> None:
    """Test fitness level assessment."""
    chat_engine.process_message("Hi")
    chat_engine.process_message("Lose weight")
    response = chat_engine.process_message("I'm a beginner")
    assert response.current_state == ConversationStateEnum.ASSESS_EQUIPMENT
    assert response.user_profile.level == LevelEnum.BEGINNER


def test_equipment_assessment(chat_engine: ChatEngine) -> None:
    """Test equipment assessment."""
    chat_engine.process_message("Hi")
    chat_engine.process_message("Muscle gain")
    chat_engine.process_message("Intermediate")
    response = chat_engine.process_message("Full gym access")
    assert response.current_state == ConversationStateEnum.GENERATE_PLAN
    assert response.user_profile.equipment == EquipmentEnum.FULL_GYM


def test_plan_generation(chat_engine: ChatEngine) -> None:
    """Test workout plan generation."""
    chat_engine.process_message("Hi")
    chat_engine.process_message("Build muscle")
    chat_engine.process_message("Intermediate")
    response = chat_engine.process_message("Full gym")
    assert response.current_state == ConversationStateEnum.NUTRITION_TIPS
    assert response.user_profile.goal == GoalEnum.MUSCLE_GAIN
    assert "Personalized" in response.assistant_message


def test_session_persistence(chat_engine: ChatEngine) -> None:
    """Test session persistence across messages."""
    response1 = chat_engine.process_message("Hi")
    session_id = response1.session_id

    response2 = chat_engine.process_message("Weight loss", session_id)
    assert response2.session_id == session_id
    assert len(response2.conversation_history) == 2


def test_conversation_history(chat_engine: ChatEngine) -> None:
    """Test conversation history tracking."""
    chat_engine.process_message("Hello")
    response = chat_engine.process_message("I want fitness")
    assert len(response.conversation_history) >= 2
    assert response.conversation_history[0].role == "user"
    assert response.conversation_history[1].role == "assistant"


def test_muscle_gain_goal_detection(chat_engine: ChatEngine) -> None:
    """Test detection of muscle gain goal."""
    chat_engine.process_message("Hi")
    response = chat_engine.process_message("I want to build muscle")
    assert response.user_profile.goal == GoalEnum.MUSCLE_GAIN


def test_flexibility_goal_detection(chat_engine: ChatEngine) -> None:
    """Test detection of flexibility goal."""
    chat_engine.process_message("Hi")
    response = chat_engine.process_message("I want better flexibility")
    assert response.user_profile.goal == GoalEnum.FLEXIBILITY_MOBILITY


def test_multiple_sessions(chat_engine: ChatEngine) -> None:
    """Test multiple independent sessions."""
    response1 = chat_engine.process_message("Hi")
    session_id1 = response1.session_id

    response2 = chat_engine.process_message("Hi")
    session_id2 = response2.session_id

    assert session_id1 != session_id2
    assert len(chat_engine.sessions) == 2


def test_suggested_responses_provided(chat_engine: ChatEngine) -> None:
    """Test that suggested responses are provided."""
    response = chat_engine.process_message("Hi")
    assert len(response.suggested_responses) > 0
    assert all(isinstance(r, str) for r in response.suggested_responses)
