"""Pydantic models for request/response validation."""

from enum import Enum
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class GoalEnum(str, Enum):
    """User fitness goals."""

    WEIGHT_LOSS = "weight_loss"
    MUSCLE_GAIN = "muscle_gain"
    GENERAL_FITNESS = "general_fitness"
    FLEXIBILITY_MOBILITY = "flexibility_mobility"


class LevelEnum(str, Enum):
    """User fitness experience levels."""

    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class EquipmentEnum(str, Enum):
    """Available equipment types."""

    NO_EQUIPMENT = "no_equipment"
    BASIC_HOME = "basic_home"
    FULL_GYM = "full_gym"


class ConversationStateEnum(str, Enum):
    """Conversation state machine states."""

    GREETING = "greeting"
    ASSESS_GOAL = "assess_goal"
    ASSESS_LEVEL = "assess_level"
    ASSESS_EQUIPMENT = "assess_equipment"
    GENERATE_PLAN = "generate_plan"
    NUTRITION_TIPS = "nutrition_tips"
    EXERCISE_QA = "exercise_qa"
    FOLLOW_UP = "follow_up"


class UserProfile(BaseModel):
    """User fitness profile."""

    goal: Optional[GoalEnum] = None
    level: Optional[LevelEnum] = None
    equipment: Optional[EquipmentEnum] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    available_hours_per_week: Optional[float] = None

    class Config:
        """Pydantic config."""

        use_enum_values = True


class Exercise(BaseModel):
    """Exercise details."""

    id: str = Field(..., description="Unique exercise identifier")
    name: str = Field(..., description="Exercise name")
    muscle_groups: List[str] = Field(..., description="Primary and secondary muscle groups")
    difficulty: LevelEnum = Field(..., description="Difficulty level")
    equipment_needed: List[EquipmentEnum] = Field(
        ..., description="Equipment required"
    )
    instructions: str = Field(..., description="Step-by-step instructions")
    common_mistakes: str = Field(..., description="Common mistakes to avoid")
    video_url: Optional[str] = Field(None, description="Link to instructional video")
    duration_seconds: int = Field(..., description="Typical duration in seconds")
    calories_per_minute: Optional[float] = Field(
        None, description="Estimated calorie burn per minute"
    )

    class Config:
        """Pydantic config."""

        use_enum_values = True


class WorkoutExercise(BaseModel):
    """Exercise within a workout session."""

    exercise_id: str = Field(..., description="Exercise identifier")
    name: str = Field(..., description="Exercise name")
    sets: int = Field(..., description="Number of sets")
    reps: int = Field(..., description="Repetitions per set")
    duration_seconds: Optional[int] = Field(None, description="Duration if timed")
    rest_seconds: int = Field(..., description="Rest time between sets")
    notes: Optional[str] = Field(None, description="Additional notes or modifications")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class WorkoutSession(BaseModel):
    """Single workout session."""

    day: str = Field(..., description="Day of the week")
    goal_focus: str = Field(..., description="Workout focus (e.g., Upper Body, Cardio)")
    duration_minutes: int = Field(..., description="Total session duration")
    warm_up: str = Field(..., description="Warm-up instructions")
    exercises: List[WorkoutExercise] = Field(..., description="Main exercises")
    cool_down: str = Field(..., description="Cool-down instructions")
    estimated_calories: int = Field(..., description="Estimated calories burned")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class WorkoutPlan(BaseModel):
    """Weekly workout plan."""

    plan_name: str = Field(..., description="Plan name")
    description: str = Field(..., description="Plan description")
    goal: GoalEnum = Field(..., description="User goal")
    level: LevelEnum = Field(..., description="User level")
    equipment: EquipmentEnum = Field(..., description="Equipment available")
    duration_weeks: int = Field(default=4, description="Plan duration in weeks")
    sessions_per_week: int = Field(..., description="Number of sessions per week")
    total_weekly_calories: int = Field(..., description="Estimated total calories burned per week")
    sessions: List[WorkoutSession] = Field(..., description="Daily sessions")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class ChatMessage(BaseModel):
    """Single chat message."""

    role: str = Field(..., description="Role: 'user' or 'assistant'")
    content: str = Field(..., description="Message content")
    timestamp: Optional[str] = Field(None, description="ISO 8601 timestamp")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class ChatRequest(BaseModel):
    """Chat API request."""

    message: str = Field(..., min_length=1, description="User message")
    session_id: Optional[str] = Field(None, description="Session identifier")
    user_profile: Optional[UserProfile] = Field(None, description="User profile")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class ChatResponse(BaseModel):
    """Chat API response."""

    session_id: str = Field(..., description="Session identifier")
    assistant_message: str = Field(..., description="Assistant response")
    current_state: ConversationStateEnum = Field(..., description="Current conversation state")
    user_profile: UserProfile = Field(..., description="Updated user profile")
    conversation_history: List[ChatMessage] = Field(..., description="Chat history")
    suggested_responses: List[str] = Field(..., description="Quick reply suggestions")
    quick_actions: Optional[Dict[str, Any]] = Field(None, description="Available quick actions")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class ExercisesResponse(BaseModel):
    """Response for exercises endpoint."""

    exercises: List[Exercise] = Field(..., description="List of exercises")
    total: int = Field(..., description="Total number of exercises")
    filters: Optional[Dict[str, Any]] = Field(None, description="Applied filters")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class PlansResponse(BaseModel):
    """Response for workout plans endpoint."""

    plans: List[WorkoutPlan] = Field(..., description="List of workout plans")
    total: int = Field(..., description="Total number of plans")

    class Config:
        """Pydantic config."""

        use_enum_values = True


class NutritionTip(BaseModel):
    """Nutrition guidance."""

    title: str = Field(..., description="Tip title")
    description: str = Field(..., description="Detailed description")
    goal: Optional[GoalEnum] = Field(None, description="Applicable goal")
    calorie_target: Optional[str] = Field(None, description="Calorie guidance")

    class Config:
        """Pydantic config."""

        use_enum_values = True
