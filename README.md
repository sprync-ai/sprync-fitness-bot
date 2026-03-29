# Sprync AI Fitness Coaching Chatbot

> Production-quality AI-powered fitness coaching assistant with personalized workout planning, exercise database, and nutrition guidance.

**Built by Sprync AI** - Sophisticated fitness technology for the modern athlete.

---

## Overview

Sprync AI Fitness Coaching Chatbot is a full-stack, production-ready application that delivers personalized fitness coaching through an intelligent conversational interface. The system uses a sophisticated state machine to guide users through goal assessment, fitness level evaluation, and equipment availability to generate completely customized workout plans.

### Key Features

- **Intelligent Conversation Engine**: State machine-based dialogue system with 8 conversation states
- **Personalized Workout Planning**: Dynamic 5-day workout plans tailored to user goals, experience, and equipment
- **Comprehensive Exercise Database**: 40+ exercises with detailed instructions, form cues, and modification options
- **Nutrition Guidance**: Goal-specific nutrition advice (weight loss, muscle gain, general fitness, flexibility)
- **Session Management**: Persistent multi-user session handling with full conversation history
- **Modern UI**: Beautiful React-based chat interface with real-time updates
- **Production Deployment**: Docker support with Render.yaml for easy cloud deployment

---

## Tech Stack

### Backend
- **Framework**: FastAPI 0.104.1
- **Server**: Uvicorn with async support
- **Validation**: Pydantic v2
- **Python**: 3.11+
- **Testing**: pytest with async support

### Frontend
- **React**: 18 (via CDN)
- **Styling**: Tailwind CSS + Custom CSS
- **HTTP**: Fetch API
- **No build step required** - runs directly in browser

### Deployment
- **Containerization**: Docker & Docker Compose
- **Cloud**: Render.yaml ready
- **CORS**: Fully configured for multiple origins

---

## Project Structure

```
sprync-fitness-bot/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI application entry
│   │   ├── config.py               # Settings management
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py          # Pydantic models (15+ models)
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── chat_engine.py      # Conversation state machine (500+ lines)
│   │   │   ├── workout.py          # Plan generation (500+ lines)
│   │   │   ├── exercises.py        # 40+ exercises with metadata
│   │   │   └── nutrition.py        # Nutrition guidance service
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── chat.py             # API endpoints
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_chat.py            # 10+ test cases
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── index.html
│   └── static/
│       ├── app.jsx                 # React main component (300+ lines)
│       └── styles.css              # Custom fitness theme (800+ lines)
├── docker-compose.yml
├── render.yaml
├── .env.example
├── .gitignore
└── README.md
```

---

## Quick Start

### 1. Local Development

#### Prerequisites
- Python 3.11+
- Docker & Docker Compose (optional)
- Git

#### Setup Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### Run Backend

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at `http://localhost:8000`
API docs: `http://localhost:8000/api/docs`

#### Run Frontend

Serve the frontend directory:

```bash
cd frontend
python3 -m http.server 3000
```

Frontend will be available at `http://localhost:3000`

### 2. Docker Deployment

Build and run everything:

```bash
docker-compose up --build
```

- Backend: `http://localhost:8000`
- Frontend: `http://localhost:3000` (via Node)
- API Docs: `http://localhost:8000/api/docs`

### 3. Production Deployment (Render)

1. Push code to GitHub
2. Create new Render services from `render.yaml`
3. Set environment variables
4. Deploy

---

## API Documentation

### Chat Endpoint

**POST** `/api/chat`

Send a user message and receive AI response with state management.

**Request:**
```json
{
  "message": "I want to lose weight",
  "session_id": "optional-uuid"
}
```

**Response:**
```json
{
  "session_id": "uuid",
  "assistant_message": "Great! Now tell me your fitness level...",
  "current_state": "assess_level",
  "user_profile": {
    "goal": "weight_loss",
    "level": null,
    "equipment": null
  },
  "conversation_history": [...],
  "suggested_responses": [
    "Beginner - I'm just starting out",
    "Intermediate - I work out regularly",
    "Advanced - I'm very experienced"
  ],
  "quick_actions": {}
}
```

### Exercises Endpoint

**GET** `/api/exercises`

Get exercises with optional filtering.

**Query Parameters:**
- `muscle_group`: Filter by muscle group (chest, back, legs, etc.)
- `level`: Filter by difficulty (beginner, intermediate, advanced)
- `equipment`: Filter by equipment needed
- `search`: Search by exercise name

**Example:**
```bash
GET /api/exercises?muscle_group=chest&level=beginner
```

**Response:**
```json
{
  "exercises": [
    {
      "id": "push_ups",
      "name": "Push-ups",
      "muscle_groups": ["chest", "shoulders", "triceps"],
      "difficulty": "beginner",
      "equipment_needed": ["no_equipment"],
      "instructions": "...",
      "common_mistakes": "...",
      "video_url": "...",
      "duration_seconds": 60,
      "calories_per_minute": 5.5
    }
  ],
  "total": 1,
  "filters": {...}
}
```

### Health Check

**GET** `/api/health`

```bash
curl http://localhost:8000/api/health
# {"status": "healthy", "service": "Sprync AI Fitness Bot"}
```

### Session Management

**GET** `/api/sessions/{session_id}/history`

Retrieve complete session history.

**POST** `/api/session/{session_id}/reset`

Reset a conversation session.

---

## Conversation States

The chatbot uses an 8-state machine for intelligent conversation flow:

1. **GREETING** - Welcome and introduce system
2. **ASSESS_GOAL** - Determine fitness goal
   - Weight Loss
   - Muscle Gain
   - General Fitness
   - Flexibility/Mobility

3. **ASSESS_LEVEL** - Evaluate experience level
   - Beginner
   - Intermediate
   - Advanced

4. **ASSESS_EQUIPMENT** - Check available equipment
   - No Equipment (bodyweight)
   - Basic Home (dumbbells, bands)
   - Full Gym

5. **GENERATE_PLAN** - Create personalized workout plan
6. **NUTRITION_TIPS** - Provide nutrition guidance
7. **EXERCISE_QA** - Answer exercise questions
8. **FOLLOW_UP** - Support and additional guidance

---

## Exercise Database

**40+ exercises** across all categories:

### Upper Body (Push)
- Push-ups, Bench Press, Dumbbell Press, Tricep Dips

### Upper Body (Pull)
- Pull-ups, Barbell Rows, Lat Pulldown, Bicep Curls

### Core
- Planks, Crunches, Leg Raises, Russian Twists, Dead Bug, Side Plank, Bicycle Crunches, Pallof Press

### Lower Body
- Squats, Barbell Squats, Lunges, Deadlifts, Leg Press, Leg Curls, Calf Raises

### Cardio
- Jumping Jacks, Burpees, Mountain Climbers, High Knees, Jump Rope

### Flexibility/Mobility
- Child's Pose, Cat-Cow, Quad Stretch, Hamstring Stretch, Downward Dog, Shoulder Rolls

Each exercise includes:
- Detailed step-by-step instructions
- Common mistakes to avoid
- Video reference links
- Difficulty level
- Equipment requirements
- Calorie burn estimates
- Muscle group targets

---

## Workout Plans

Generates complete 4-week, 5-day workout plans based on user profile:

### Weight Loss Plan
- High-intensity cardio focus
- 5 sessions/week, 40-45 min each
- ~1,430 calories/week burn
- HIIT sessions and cardio emphasis

### Muscle Gain Plan
- Hypertrophy focus with compound lifts
- 5 sessions/week, 50-60 min each
- Progressive overload emphasis
- Split routine (Push/Pull/Legs)

### General Fitness Plan
- Balanced strength & cardio
- 5 sessions/week, 35-50 min each
- Includes active recovery
- Moderate calorie burn (~1,100/week)

### Flexibility/Mobility Plan
- Stretching and recovery focus
- 5 sessions/week, 30-50 min each
- Joint health emphasis
- Low intensity, high frequency

Each plan includes:
- 5 daily sessions with specific focus
- Warm-up routines
- Exercise list with sets/reps/rest
- Cool-down instructions
- Estimated calorie expenditure

---

## Testing

Run the test suite:

```bash
cd backend
pytest tests/ -v
```

**Test Coverage:**
- Conversation state transitions
- Goal/level/equipment detection
- Session persistence
- Message history tracking
- User profile updates
- Plan generation

---

## Environment Variables

Create `.env` file from `.env.example`:

```bash
cp .env.example .env
```

**Available Variables:**
- `DEBUG` - Enable debug mode (default: false)
- `API_TITLE` - Application title
- `API_VERSION` - API version
- `ALLOWED_ORIGINS` - CORS allowed origins
- `LLM_MODEL` - LLM model for future integration
- `SESSION_TIMEOUT_MINUTES` - Session expiry time

---

## Performance & Scalability

- **Async/Await**: Full async support with FastAPI
- **In-Memory Sessions**: Quick session retrieval (can be extended to Redis)
- **Efficient Filtering**: Fast exercise database queries
- **Static Generation**: All workout plans generated on-demand
- **CORS Optimized**: Proper origin handling for multiple deployments

---

## Customization

### Add New Exercises

Edit `backend/app/services/exercises.py`:

```python
Exercise(
    id="new_exercise",
    name="Exercise Name",
    muscle_groups=["target"],
    difficulty=LevelEnum.BEGINNER,
    equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
    instructions="Step-by-step...",
    common_mistakes="Common errors...",
    video_url="https://...",
    duration_seconds=45,
    calories_per_minute=5.0,
)
```

### Modify Conversation Flow

Edit `backend/app/services/chat_engine.py`:
- Adjust state transitions in `state_transitions` dict
- Modify response logic in `_handle_*` methods
- Add new states to `ConversationStateEnum`

### Update Styling

Modify `frontend/static/styles.css` for custom colors/themes.

---

## Deployment Checklist

- [ ] Environment variables configured
- [ ] CORS origins updated
- [ ] Database connection (if needed)
- [ ] Email service (if notifications needed)
- [ ] Monitoring/logging setup
- [ ] SSL certificate configured
- [ ] Rate limiting enabled
- [ ] API documentation reviewed

---

## Future Enhancements

- Integration with LLM APIs (OpenAI, Anthropic)
- User accounts and progress tracking
- Video demonstrations for exercises
- PDF workout plan export
- Progress photo tracking
- Wearable integration (steps, calories)
- Social features (community, challenges)
- Mobile app version
- Voice interaction
- Nutrition meal planning with recipes

---

## Security

- CORS properly configured
- Pydantic validation on all inputs
- Environment variables for sensitive config
- No hardcoded secrets
- Safe defaults for all settings
- Input sanitization in chat messages

---

## Support

For issues, feature requests, or questions:
1. Check API documentation at `/api/docs`
2. Review test suite for usage examples
3. Check conversation state flow in `chat_engine.py`

---

## License

Built by Sprync AI for portfolio demonstration.

---

## About Sprync AI

Sprync AI is a boutique AI development firm building sophisticated fitness and wellness technology. This chatbot demonstrates our capability to create production-ready, full-stack applications with intelligent conversation systems.

**Key Capabilities:**
- Full-stack development (Python/FastAPI, React, DevOps)
- Conversational AI systems
- Database design and optimization
- Cloud deployment and scaling
- Test-driven development
- Production-quality code

---

**Version**: 1.0.0
**Last Updated**: March 2026
**Status**: Production Ready
