"""Conversation state machine and chat engine logic."""

import uuid
import json
from datetime import datetime
from typing import List, Dict, Optional
from app.models.schemas import (
    ChatMessage,
    ChatResponse,
    ConversationStateEnum,
    UserProfile,
    GoalEnum,
    LevelEnum,
    EquipmentEnum,
    WorkoutPlan,
)
from app.services.workout import WorkoutPlanGenerator
from app.services.nutrition import NutritionService


class ConversationSession:
    """Manages a single user conversation session."""

    def __init__(self, session_id: Optional[str] = None):
        """Initialize a conversation session."""
        self.session_id = session_id or str(uuid.uuid4())
        self.current_state = ConversationStateEnum.GREETING
        self.user_profile = UserProfile()
        self.conversation_history: List[ChatMessage] = []
        self.generated_plan: Optional[WorkoutPlan] = None
        self.last_activity = datetime.utcnow()

    def add_message(self, role: str, content: str, metadata: Optional[Dict] = None) -> ChatMessage:
        """Add a message to history."""
        message = ChatMessage(
            role=role,
            content=content,
            timestamp=datetime.utcnow().isoformat(),
            metadata=metadata or {},
        )
        self.conversation_history.append(message)
        self.last_activity = datetime.utcnow()
        return message

    def to_dict(self) -> Dict:
        """Convert session to dictionary."""
        return {
            "session_id": self.session_id,
            "current_state": self.current_state,
            "user_profile": self.user_profile.dict(),
            "conversation_history": [m.dict() for m in self.conversation_history],
            "generated_plan": self.generated_plan.dict() if self.generated_plan else None,
            "last_activity": self.last_activity.isoformat(),
        }


class ChatEngine:
    """Main chat conversation engine with state management."""

    def __init__(self):
        """Initialize chat engine."""
        self.sessions: Dict[str, ConversationSession] = {}
        self.state_transitions = {
            ConversationStateEnum.GREETING: [ConversationStateEnum.ASSESS_GOAL],
            ConversationStateEnum.ASSESS_GOAL: [ConversationStateEnum.ASSESS_LEVEL],
            ConversationStateEnum.ASSESS_LEVEL: [ConversationStateEnum.ASSESS_EQUIPMENT],
            ConversationStateEnum.ASSESS_EQUIPMENT: [ConversationStateEnum.GENERATE_PLAN],
            ConversationStateEnum.GENERATE_PLAN: [
                ConversationStateEnum.NUTRITION_TIPS,
                ConversationStateEnum.EXERCISE_QA,
            ],
            ConversationStateEnum.NUTRITION_TIPS: [
                ConversationStateEnum.EXERCISE_QA,
                ConversationStateEnum.FOLLOW_UP,
            ],
            ConversationStateEnum.EXERCISE_QA: [
                ConversationStateEnum.NUTRITION_TIPS,
                ConversationStateEnum.FOLLOW_UP,
            ],
            ConversationStateEnum.FOLLOW_UP: [ConversationStateEnum.FOLLOW_UP],
        }

    def get_or_create_session(self, session_id: Optional[str] = None) -> ConversationSession:
        """Get existing session or create new one."""
        if session_id and session_id in self.sessions:
            return self.sessions[session_id]

        session = ConversationSession(session_id)
        self.sessions[session.session_id] = session
        return session

    def process_message(
        self, user_message: str, session_id: Optional[str] = None
    ) -> ChatResponse:
        """Process user message and generate response."""
        session = self.get_or_create_session(session_id)
        session.add_message("user", user_message)

        # State-specific logic
        if session.current_state == ConversationStateEnum.GREETING:
            response = self._handle_greeting(session)
        elif session.current_state == ConversationStateEnum.ASSESS_GOAL:
            response = self._handle_goal_assessment(session, user_message)
        elif session.current_state == ConversationStateEnum.ASSESS_LEVEL:
            response = self._handle_level_assessment(session, user_message)
        elif session.current_state == ConversationStateEnum.ASSESS_EQUIPMENT:
            response = self._handle_equipment_assessment(session, user_message)
        elif session.current_state == ConversationStateEnum.GENERATE_PLAN:
            response = self._handle_plan_generation(session)
        elif session.current_state == ConversationStateEnum.NUTRITION_TIPS:
            response = self._handle_nutrition_tips(session, user_message)
        elif session.current_state == ConversationStateEnum.EXERCISE_QA:
            response = self._handle_exercise_qa(session, user_message)
        else:  # FOLLOW_UP
            response = self._handle_follow_up(session, user_message)

        session.add_message("assistant", response.assistant_message)
        return response

    def _handle_greeting(self, session: ConversationSession) -> ChatResponse:
        """Handle initial greeting."""
        session.current_state = ConversationStateEnum.ASSESS_GOAL

        return ChatResponse(
            session_id=session.session_id,
            assistant_message="Welcome to Sprync AI Fitness Coaching! 💪 I'm here to create a personalized workout plan just for you.\n\nLet's start by understanding your fitness goal. What are you looking to achieve?",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "Weight Loss - I want to lose weight",
                "Muscle Gain - I want to build muscle",
                "General Fitness - I want overall fitness",
                "Flexibility - I want better mobility",
            ],
        )

    def _handle_goal_assessment(
        self, session: ConversationSession, user_message: str
    ) -> ChatResponse:
        """Handle fitness goal assessment."""
        # Detect goal from message
        message_lower = user_message.lower()
        goal = None

        if any(word in message_lower for word in ["weight loss", "lose", "fat", "slim", "diet"]):
            goal = GoalEnum.WEIGHT_LOSS
        elif any(word in message_lower for word in ["muscle", "gain", "build", "strength"]):
            goal = GoalEnum.MUSCLE_GAIN
        elif any(word in message_lower for word in ["general", "overall", "fitness", "healthy"]):
            goal = GoalEnum.GENERAL_FITNESS
        elif any(
            word in message_lower
            for word in ["flexibility", "mobility", "stretch", "yoga", "recovery"]
        ):
            goal = GoalEnum.FLEXIBILITY_MOBILITY

        session.user_profile.goal = goal or GoalEnum.GENERAL_FITNESS
        session.current_state = ConversationStateEnum.ASSESS_LEVEL

        goal_text = (
            "Weight Loss"
            if session.user_profile.goal == GoalEnum.WEIGHT_LOSS
            else "Muscle Building"
            if session.user_profile.goal == GoalEnum.MUSCLE_GAIN
            else "Flexibility"
            if session.user_profile.goal == GoalEnum.FLEXIBILITY_MOBILITY
            else "General Fitness"
        )

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=f"Great! I've noted that your goal is {goal_text}. 🎯\n\nNow, what's your current fitness experience level?",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "Beginner - I'm just starting out",
                "Intermediate - I work out regularly",
                "Advanced - I'm very experienced",
            ],
        )

    def _handle_level_assessment(
        self, session: ConversationSession, user_message: str
    ) -> ChatResponse:
        """Handle fitness level assessment."""
        message_lower = user_message.lower()
        level = None

        if any(word in message_lower for word in ["beginner", "start", "new", "first"]):
            level = LevelEnum.BEGINNER
        elif any(word in message_lower for word in ["intermediate", "regular", "experience"]):
            level = LevelEnum.INTERMEDIATE
        elif any(word in message_lower for word in ["advanced", "experienced", "expert"]):
            level = LevelEnum.ADVANCED

        session.user_profile.level = level or LevelEnum.BEGINNER
        session.current_state = ConversationStateEnum.ASSESS_EQUIPMENT

        level_text = (
            "Beginner" if session.user_profile.level == LevelEnum.BEGINNER else "Intermediate"
            if session.user_profile.level == LevelEnum.INTERMEDIATE
            else "Advanced"
        )

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=f"Perfect! {level_text} level it is. 💪\n\nWhat equipment do you have access to for workouts?",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "No Equipment - Bodyweight only",
                "Basic Home - Dumbbells, resistance bands",
                "Full Gym - All equipment available",
            ],
        )

    def _handle_equipment_assessment(
        self, session: ConversationSession, user_message: str
    ) -> ChatResponse:
        """Handle equipment assessment."""
        message_lower = user_message.lower()
        equipment = None

        if any(word in message_lower for word in ["no", "bodyweight", "nothing", "home"]):
            equipment = EquipmentEnum.NO_EQUIPMENT
        elif any(
            word in message_lower
            for word in ["basic", "dumbbell", "band", "home", "limited"]
        ):
            equipment = EquipmentEnum.BASIC_HOME
        elif any(word in message_lower for word in ["full", "gym", "all", "equipment"]):
            equipment = EquipmentEnum.FULL_GYM

        session.user_profile.equipment = equipment or EquipmentEnum.NO_EQUIPMENT
        session.current_state = ConversationStateEnum.GENERATE_PLAN

        equipment_text = (
            "No Equipment"
            if session.user_profile.equipment == EquipmentEnum.NO_EQUIPMENT
            else "Basic Home Equipment"
            if session.user_profile.equipment == EquipmentEnum.BASIC_HOME
            else "Full Gym Access"
        )

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=f"Excellent! {equipment_text} is perfect. 🏋️\n\nNow I'm creating your personalized workout plan... This should take just a moment!",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[],
        )

    def _handle_plan_generation(self, session: ConversationSession) -> ChatResponse:
        """Handle workout plan generation."""
        # Generate workout plan
        plan = WorkoutPlanGenerator.generate_plan(
            session.user_profile.goal, session.user_profile.level, session.user_profile.equipment
        )
        session.generated_plan = plan

        # Format plan summary
        plan_summary = f"🎉 Your Personalized Workout Plan: {plan.plan_name}\n\n"
        plan_summary += f"{plan.description}\n\n"
        plan_summary += f"📋 Plan Details:\n"
        plan_summary += f"• Duration: {plan.duration_weeks} weeks\n"
        plan_summary += f"• Sessions per week: {plan.sessions_per_week}\n"
        plan_summary += f"• Est. weekly calories: {plan.total_weekly_calories}\n"
        plan_summary += f"\nYour weekly schedule:\n"
        for session_item in plan.sessions:
            plan_summary += f"  • {session_item.day}: {session_item.goal_focus} ({session_item.duration_minutes} min)\n"

        session.current_state = ConversationStateEnum.NUTRITION_TIPS

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=plan_summary
            + "\n\nWould you like nutrition guidance to complement your training?",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "Yes, show me nutrition tips",
                "Tell me about specific exercises",
                "Ready to start!",
            ],
            quick_actions={
                "view_full_plan": True,
                "download_pdf": True,
                "share_plan": True,
            },
        )

    def _handle_nutrition_tips(
        self, session: ConversationSession, user_message: str
    ) -> ChatResponse:
        """Handle nutrition guidance."""
        tips = NutritionService.get_nutrition_tips(session.user_profile.goal)

        tips_summary = "🥗 Nutrition Guidance for Your Goal\n\n"
        for tip in tips[:3]:  # Show top 3 tips
            tips_summary += f"✓ {tip.title}\n{tip.description}\n\n"

        session.current_state = ConversationStateEnum.EXERCISE_QA

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=tips_summary
            + "Would you like details about specific exercises or are you ready to start your plan?",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "Show me exercise details",
                "More nutrition tips",
                "I'm ready to start!",
            ],
        )

    def _handle_exercise_qa(
        self, session: ConversationSession, user_message: str
    ) -> ChatResponse:
        """Handle exercise Q&A."""
        # Basic exercise Q&A response
        if session.generated_plan:
            # Get exercises from first workout session
            first_session = session.generated_plan.sessions[0]
            exercises_list = "\n".join(
                [f"  • {ex.name} - {ex.sets}x{ex.reps if ex.reps > 0 else ex.duration_seconds}sec"]
                for ex in first_session.exercises
            )

            response_text = f"💪 Key Exercises in Your Plan\n\n"
            response_text += f"From your first session ({first_session.day}):\n"
            response_text += exercises_list
            response_text += "\n\nEach exercise includes detailed instructions, common mistakes to avoid, and video references."
        else:
            response_text = "I can provide details on any exercise. Just ask about the specific movement, and I'll explain proper form, alternatives, and tips!"

        session.current_state = ConversationStateEnum.FOLLOW_UP

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=response_text
            + "\n\nWhat would you like to know more about?",
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "How do I do proper form?",
                "What are alternatives?",
                "Let's get started!",
            ],
        )

    def _handle_follow_up(self, session: ConversationSession, user_message: str) -> ChatResponse:
        """Handle follow-up questions."""
        # Intelligent follow-up based on user input
        message_lower = user_message.lower()

        if any(
            word in message_lower
            for word in ["start", "ready", "begin", "go", "let's", "today"]
        ):
            response = "🚀 Perfect! Here's how to get started:\n\n1. Warm up for 5 minutes\n2. Complete today's exercises\n3. Cool down with stretches\n4. Track your progress\n\nYou've got this! 💪\n\nFeel free to ask questions anytime. Would you like a reminder schedule or have other questions?"
        elif any(
            word in message_lower
            for word in ["form", "proper", "how", "technique", "correct"]
        ):
            response = "Great question! Proper form is crucial for:\n✓ Preventing injuries\n✓ Maximizing results\n✓ Building good habits\n\nEach exercise in your plan includes:\n• Step-by-step instructions\n• Common mistakes to avoid\n• Video references\n\nWhat specific exercise would you like form tips for?"
        elif any(word in message_lower for word in ["alternative", "modify", "easier", "harder"]):
            response = "Excellent! There are modifications for every exercise:\n\nFor easier versions: Reduce range of motion or use assistance\nFor harder versions: Increase reps, sets, or use weights\n\nYour plan is adaptable to your current fitness level. What exercise would you like to modify?"
        elif any(
            word in message_lower
            for word in ["question", "help", "ask", "confused", "unclear"]
        ):
            response = "I'm here to help! Ask me anything about:\n• Exercise form and technique\n• Workout modifications\n• Nutrition guidance\n• Progress tracking\n• Recovery tips\n\nWhat's on your mind?"
        else:
            response = "Great! I'm here to support your fitness journey. You can ask me about:\n✓ Exercise details and form\n✓ Nutrition and meal planning\n✓ Workout modifications\n✓ Progress tracking\n✓ Recovery and rest\n\nWhat would you like to know?"

        return ChatResponse(
            session_id=session.session_id,
            assistant_message=response,
            current_state=session.current_state,
            user_profile=session.user_profile,
            conversation_history=session.conversation_history,
            suggested_responses=[
                "Tell me more",
                "Ask another question",
                "Let's start now!",
            ],
        )
