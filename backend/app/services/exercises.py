"""Exercise database and management."""

from typing import List, Dict, Optional
from app.models.schemas import (
    Exercise,
    LevelEnum,
    EquipmentEnum,
)


class ExerciseDatabase:
    """Comprehensive exercise database."""

    @staticmethod
    def get_all_exercises() -> List[Exercise]:
        """Get all available exercises."""
        return [
            # Upper Body - Push
            Exercise(
                id="push_ups",
                name="Push-ups",
                muscle_groups=["chest", "shoulders", "triceps"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Start in plank position with hands shoulder-width apart. 2. Lower your body until chest nearly touches floor. 3. Push back up to starting position. 4. Keep elbows close to body.",
                common_mistakes="Sagging hips, flaring elbows too wide, incomplete range of motion",
                video_url="https://www.youtube.com/watch?v=IODxDxX7oi4",
                duration_seconds=60,
                calories_per_minute=5.5,
            ),
            Exercise(
                id="bench_press",
                name="Barbell Bench Press",
                muscle_groups=["chest", "shoulders", "triceps"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Lie on flat bench with feet on floor. 2. Grip barbell slightly wider than shoulders. 3. Lower bar to chest. 4. Press bar back up explosively. 5. Maintain control throughout.",
                common_mistakes="Bouncing bar off chest, uneven rep speed, arching back excessively",
                video_url="https://www.youtube.com/watch?v=gRVjAtPtqMU",
                duration_seconds=45,
                calories_per_minute=6.0,
            ),
            Exercise(
                id="dumbbell_press",
                name="Dumbbell Shoulder Press",
                muscle_groups=["shoulders", "triceps"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.BASIC_HOME, EquipmentEnum.FULL_GYM],
                instructions="1. Sit or stand with dumbbells at shoulder height. 2. Press dumbbells overhead. 3. Lower back to shoulder height with control. 4. Maintain upright posture.",
                common_mistakes="Arching lower back, pressing forward instead of up, elbows flaring",
                video_url="https://www.youtube.com/watch?v=QEQcVs-_oO4",
                duration_seconds=50,
                calories_per_minute=5.8,
            ),
            Exercise(
                id="tricep_dips",
                name="Tricep Dips",
                muscle_groups=["triceps", "chest", "shoulders"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT, EquipmentEnum.BASIC_HOME],
                instructions="1. Use parallel bars or bench. 2. Lower body by bending elbows. 3. Keep elbows close to body. 4. Press back up to starting position.",
                common_mistakes="Elbows flaring out, partial range of motion, leaning too far forward",
                video_url="https://www.youtube.com/watch?v=0326dy_-DgE",
                duration_seconds=55,
                calories_per_minute=5.2,
            ),
            # Upper Body - Pull
            Exercise(
                id="pull_ups",
                name="Pull-ups",
                muscle_groups=["back", "biceps"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT, EquipmentEnum.FULL_GYM],
                instructions="1. Grip bar slightly wider than shoulder width. 2. Pull body up until chin clears bar. 3. Lower with control. 4. Keep core engaged throughout.",
                common_mistakes="Kipping motion, incomplete range of motion, shoulders shrugging",
                video_url="https://www.youtube.com/watch?v=eGo4IYlbE5g",
                duration_seconds=40,
                calories_per_minute=6.5,
            ),
            Exercise(
                id="barbell_rows",
                name="Barbell Rows",
                muscle_groups=["back", "lats", "biceps"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Stand with feet hip-width apart. 2. Grip bar slightly wider than shoulders. 3. Hinge at hips and pull bar to lower chest. 4. Lower with control. 5. Keep back straight.",
                common_mistakes="Rounding lower back, jerky movement, elbows too wide",
                video_url="https://www.youtube.com/watch?v=2OWF21nBBu0",
                duration_seconds=45,
                calories_per_minute=6.2,
            ),
            Exercise(
                id="lat_pulldown",
                name="Lat Pulldown",
                muscle_groups=["lats", "back", "biceps"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Sit with thighs under pad. 2. Grip bar slightly wider than shoulders. 3. Pull bar down to chest. 4. Bring bar towards upper chest. 5. Return with control.",
                common_mistakes="Swinging body, pulling down to waist instead of chest, jerky motion",
                video_url="https://www.youtube.com/watch?v=28W6t3eom0w",
                duration_seconds=50,
                calories_per_minute=5.0,
            ),
            Exercise(
                id="bicep_curls",
                name="Dumbbell Bicep Curls",
                muscle_groups=["biceps"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.BASIC_HOME, EquipmentEnum.FULL_GYM],
                instructions="1. Stand with feet hip-width apart, dumbbells in hands. 2. Curl weights towards shoulders. 3. Lower with control. 4. Keep elbows stationary at sides.",
                common_mistakes="Swinging weights, moving elbows forward, partial range of motion",
                video_url="https://www.youtube.com/watch?v=rm2-PJcvda0",
                duration_seconds=45,
                calories_per_minute=4.5,
            ),
            # Core
            Exercise(
                id="planks",
                name="Plank",
                muscle_groups=["core", "shoulders"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Start in forearm plank position. 2. Keep body straight from head to heels. 3. Engage core and hold. 4. Do not let hips sag or rise.",
                common_mistakes="Sagging hips, raising hips too high, holding breath",
                video_url="https://www.youtube.com/watch?v=pSHjTRCQxIw",
                duration_seconds=60,
                calories_per_minute=3.5,
            ),
            Exercise(
                id="crunches",
                name="Ab Crunches",
                muscle_groups=["abs"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Lie on back with knees bent. 2. Place hands behind head. 3. Lift shoulders off ground. 4. Lower back down with control. 5. Keep neck neutral.",
                common_mistakes="Pulling on neck, full sit-ups instead of crunches, jerky motion",
                video_url="https://www.youtube.com/watch?v=jDwp6NaZiE0",
                duration_seconds=40,
                calories_per_minute=3.0,
            ),
            Exercise(
                id="leg_raises",
                name="Leg Raises",
                muscle_groups=["abs", "lower_back"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Lie on back with legs straight. 2. Raise legs to 90 degrees. 3. Lower legs without touching ground. 4. Keep lower back flat on floor.",
                common_mistakes="Arching lower back, bending knees, using momentum",
                video_url="https://www.youtube.com/watch?v=pBzmaLlVKqo",
                duration_seconds=45,
                calories_per_minute=4.0,
            ),
            Exercise(
                id="russian_twists",
                name="Russian Twists",
                muscle_groups=["obliques", "core"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT, EquipmentEnum.BASIC_HOME],
                instructions="1. Sit with knees bent, feet off ground. 2. Hold weight at chest. 3. Rotate torso side to side. 4. Touch weight to ground beside you.",
                common_mistakes="Letting feet touch ground, incomplete rotation, jerky movement",
                video_url="https://www.youtube.com/watch?v=wkD8t-1eHs0",
                duration_seconds=50,
                calories_per_minute=3.8,
            ),
            # Lower Body
            Exercise(
                id="squats",
                name="Bodyweight Squats",
                muscle_groups=["quads", "glutes", "hamstrings"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand with feet shoulder-width apart. 2. Lower hips back and down. 3. Keep chest up and core engaged. 4. Return to standing position. 5. Knees should track over toes.",
                common_mistakes="Knees caving inward, forward lean, heel lift",
                video_url="https://www.youtube.com/watch?v=aclHkVjWiys",
                duration_seconds=50,
                calories_per_minute=6.0,
            ),
            Exercise(
                id="barbell_squats",
                name="Barbell Back Squats",
                muscle_groups=["quads", "glutes", "hamstrings", "back"],
                difficulty=LevelEnum.ADVANCED,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Rest bar on upper back. 2. Feet shoulder-width apart. 3. Lower hips back and down. 4. Keep chest up and back straight. 5. Return to starting position.",
                common_mistakes="Knees caving, excessive forward lean, incomplete depth",
                video_url="https://www.youtube.com/watch?v=AVfDIAx9UhQ",
                duration_seconds=50,
                calories_per_minute=7.0,
            ),
            Exercise(
                id="lunges",
                name="Walking Lunges",
                muscle_groups=["quads", "glutes", "hamstrings"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand upright. 2. Step forward with one leg. 3. Lower hips until both knees are bent 90 degrees. 4. Push back to start and repeat with other leg.",
                common_mistakes="Front knee extending past toes, leaning forward, short stride",
                video_url="https://www.youtube.com/watch?v=Z2n58m2-uAU",
                duration_seconds=55,
                calories_per_minute=5.5,
            ),
            Exercise(
                id="deadlifts",
                name="Barbell Deadlifts",
                muscle_groups=["glutes", "hamstrings", "back", "lats"],
                difficulty=LevelEnum.ADVANCED,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Stand with feet hip-width apart. 2. Grip bar with hands just outside legs. 3. Keep chest up, back straight. 4. Drive through heels to stand up. 5. Lower with control.",
                common_mistakes="Rounding lower back, knees caving, not keeping bar close to body",
                video_url="https://www.youtube.com/watch?v=p2OPUc13LFM",
                duration_seconds=45,
                calories_per_minute=7.5,
            ),
            Exercise(
                id="leg_press",
                name="Leg Press",
                muscle_groups=["quads", "glutes", "hamstrings"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Sit in leg press machine. 2. Place feet on platform shoulder-width apart. 3. Lower weight by bending knees. 4. Push platform away. 5. Keep knees over ankles.",
                common_mistakes="Knees caving inward, going too deep, uneven leg press",
                video_url="https://www.youtube.com/watch?v=IZxyjW7MIAI",
                duration_seconds=50,
                calories_per_minute=5.8,
            ),
            Exercise(
                id="leg_curls",
                name="Leg Curls",
                muscle_groups=["hamstrings"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.FULL_GYM],
                instructions="1. Lie face down on machine. 2. Place legs under pad. 3. Curl legs up towards glutes. 4. Lower with control. 5. Keep upper body still.",
                common_mistakes="Jerky movement, using hips, not full range of motion",
                video_url="https://www.youtube.com/watch?v=1Ee6d4qKJrE",
                duration_seconds=45,
                calories_per_minute=4.2,
            ),
            Exercise(
                id="calf_raises",
                name="Calf Raises",
                muscle_groups=["calves"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand upright. 2. Rise up on toes. 3. Lower heels back down. 4. Control the movement. 5. Can be done with or without weight.",
                common_mistakes="Partial range of motion, tilting body forward, too fast",
                video_url="https://www.youtube.com/watch?v=VcjuqBr1YkI",
                duration_seconds=40,
                calories_per_minute=3.0,
            ),
            # Cardio
            Exercise(
                id="jumping_jacks",
                name="Jumping Jacks",
                muscle_groups=["full_body", "cardio"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand with feet together. 2. Jump while spreading legs and raising arms. 3. Jump back to start position. 4. Maintain steady rhythm.",
                common_mistakes="Landing hard, not fully spreading legs, jerky movement",
                video_url="https://www.youtube.com/watch?v=tsJsmYBApGE",
                duration_seconds=40,
                calories_per_minute=8.0,
            ),
            Exercise(
                id="burpees",
                name="Burpees",
                muscle_groups=["full_body", "cardio"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand upright. 2. Drop to plank. 3. Do push-up. 4. Jump feet back to squat position. 5. Jump up with arms overhead.",
                common_mistakes="Sagging hips, skipping push-up, not jumping fully",
                video_url="https://www.youtube.com/watch?v=jPbHvIzwJLA",
                duration_seconds=45,
                calories_per_minute=12.0,
            ),
            Exercise(
                id="mountain_climbers",
                name="Mountain Climbers",
                muscle_groups=["cardio", "core", "shoulders"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Start in plank position. 2. Bring one knee towards chest. 3. Switch legs quickly. 4. Keep hips low. 5. Maintain steady pace.",
                common_mistakes="Hips rising and falling, too slow, jerky motion",
                video_url="https://www.youtube.com/watch?v=nmwgirgXLYM",
                duration_seconds=50,
                calories_per_minute=10.0,
            ),
            Exercise(
                id="high_knees",
                name="High Knees",
                muscle_groups=["cardio", "quads"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Run in place. 2. Drive knees up to hip height. 3. Pump arms. 4. Maintain quick pace. 5. Stay on balls of feet.",
                common_mistakes="Knees not high enough, leaning back, too slow",
                video_url="https://www.youtube.com/watch?v=8xY3m5OfKLk",
                duration_seconds=45,
                calories_per_minute=9.5,
            ),
            Exercise(
                id="jump_rope",
                name="Jump Rope",
                muscle_groups=["cardio", "calves"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.BASIC_HOME],
                instructions="1. Hold rope handles at waist height. 2. Jump on balls of feet. 3. Keep elbows close to body. 4. Maintain steady rhythm. 5. Land softly.",
                common_mistakes="Landing on heels, elbows flaring, uneven rhythm",
                video_url="https://www.youtube.com/watch?v=JywPsm4LpP8",
                duration_seconds=45,
                calories_per_minute=13.0,
            ),
            # Flexibility/Mobility
            Exercise(
                id="child_pose",
                name="Child's Pose",
                muscle_groups=["back", "shoulders"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Start on hands and knees. 2. Sink hips back to heels. 3. Extend arms forward. 4. Rest forehead on ground. 5. Breathe deeply.",
                common_mistakes="Forcing stretch, shoulders hunched, inadequate breathing",
                video_url="https://www.youtube.com/watch?v=5rvEFxuPxS0",
                duration_seconds=60,
                calories_per_minute=1.0,
            ),
            Exercise(
                id="cat_cow_stretch",
                name="Cat-Cow Stretch",
                muscle_groups=["back", "spine"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Start on hands and knees. 2. Arch back, look up (cow). 3. Round spine, tuck chin (cat). 4. Flow between positions. 5. Move with your breath.",
                common_mistakes="Jerky movement, not full range, holding breath",
                video_url="https://www.youtube.com/watch?v=inPGuHcuasE",
                duration_seconds=50,
                calories_per_minute=1.0,
            ),
            Exercise(
                id="quad_stretch",
                name="Quad Stretch",
                muscle_groups=["quads"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand on one leg. 2. Pull other foot toward glute. 3. Keep knees close together. 4. Feel stretch in front of thigh. 5. Hold 30 seconds each side.",
                common_mistakes="Pulling too hard, not upright, arching back",
                video_url="https://www.youtube.com/watch?v=nozH7Bw5hx4",
                duration_seconds=60,
                calories_per_minute=0.5,
            ),
            Exercise(
                id="hamstring_stretch",
                name="Hamstring Stretch",
                muscle_groups=["hamstrings"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Sit with one leg extended. 2. Fold forward at hips. 3. Reach towards foot. 4. Feel stretch in back of leg. 5. Hold 30 seconds each side.",
                common_mistakes="Rounding lower back, bouncing, going too deep",
                video_url="https://www.youtube.com/watch?v=AKvD7qiBG-4",
                duration_seconds=60,
                calories_per_minute=0.5,
            ),
            Exercise(
                id="downward_dog",
                name="Downward Dog",
                muscle_groups=["shoulders", "hamstrings", "calves"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Start on hands and knees. 2. Lift hips up and back. 3. Form inverted V shape. 4. Spread fingers wide. 5. Press heels toward ground.",
                common_mistakes="Shoulders not engaged, head drooping, heels forced down",
                video_url="https://www.youtube.com/watch?v=FeGQJ_SG0t4",
                duration_seconds=60,
                calories_per_minute=1.5,
            ),
            Exercise(
                id="shoulder_rolls",
                name="Shoulder Rolls",
                muscle_groups=["shoulders"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Stand upright with arms at sides. 2. Roll shoulders backward slowly. 3. Complete 10 reps. 4. Reverse direction. 5. Keep arms relaxed.",
                common_mistakes="Going too fast, jerky motion, incomplete rotation",
                video_url="https://www.youtube.com/watch?v=W1lGPw8qJdE",
                duration_seconds=30,
                calories_per_minute=1.0,
            ),
            # Core-focused
            Exercise(
                id="dead_bug",
                name="Dead Bug",
                muscle_groups=["core", "abs"],
                difficulty=LevelEnum.BEGINNER,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Lie on back with arms extended up. 2. Lift legs with knees bent 90 degrees. 3. Lower opposite arm and leg. 4. Return to start. 5. Alternate sides.",
                common_mistakes="Lower back arching, momentum, jerky movement",
                video_url="https://www.youtube.com/watch?v=Sd90dDYYDt0",
                duration_seconds=50,
                calories_per_minute=3.0,
            ),
            Exercise(
                id="side_plank",
                name="Side Plank",
                muscle_groups=["obliques", "core", "shoulders"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Lie on side with forearm on ground. 2. Stack feet or place one in front. 3. Raise hips to form straight line. 4. Hold position. 5. Keep core engaged.",
                common_mistakes="Hips sagging, elbows not under shoulder, inadequate height",
                video_url="https://www.youtube.com/watch?v=wqzf3366Qc0",
                duration_seconds=60,
                calories_per_minute=3.5,
            ),
            Exercise(
                id="bicycle_crunches",
                name="Bicycle Crunches",
                muscle_groups=["abs", "obliques"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.NO_EQUIPMENT],
                instructions="1. Lie on back with knees bent. 2. Lift shoulders off ground. 3. Pedal legs while crunching. 4. Touch elbow to opposite knee. 5. Move in controlled motion.",
                common_mistakes="Jerky movement, pulling neck, elbows not close to body",
                video_url="https://www.youtube.com/watch?v=9FGz-PAPcHA",
                duration_seconds=50,
                calories_per_minute=4.5,
            ),
            Exercise(
                id="pallof_press",
                name="Pallof Press",
                muscle_groups=["core", "obliques"],
                difficulty=LevelEnum.INTERMEDIATE,
                equipment_needed=[EquipmentEnum.BASIC_HOME, EquipmentEnum.FULL_GYM],
                instructions="1. Stand perpendicular to cable machine. 2. Hold handle at chest. 3. Press away from body. 4. Resist rotation. 5. Slowly return to chest.",
                common_mistakes="Letting body rotate, jerky press, elbows flaring",
                video_url="https://www.youtube.com/watch?v=qLkwpMHcGxs",
                duration_seconds=45,
                calories_per_minute=4.0,
            ),
        ]

    @staticmethod
    def get_exercises_by_muscle(muscle_group: str) -> List[Exercise]:
        """Get exercises targeting specific muscle group."""
        all_exercises = ExerciseDatabase.get_all_exercises()
        return [
            e
            for e in all_exercises
            if muscle_group.lower() in [m.lower() for m in e.muscle_groups]
        ]

    @staticmethod
    def get_exercises_by_level(level: LevelEnum) -> List[Exercise]:
        """Get exercises by difficulty level."""
        all_exercises = ExerciseDatabase.get_all_exercises()
        return [e for e in all_exercises if e.difficulty == level]

    @staticmethod
    def get_exercises_by_equipment(
        equipment: EquipmentEnum,
    ) -> List[Exercise]:
        """Get exercises that can be done with specific equipment."""
        all_exercises = ExerciseDatabase.get_all_exercises()
        return [e for e in all_exercises if equipment in e.equipment_needed]

    @staticmethod
    def get_exercise_by_id(exercise_id: str) -> Optional[Exercise]:
        """Get specific exercise by ID."""
        all_exercises = ExerciseDatabase.get_all_exercises()
        for exercise in all_exercises:
            if exercise.id == exercise_id:
                return exercise
        return None

    @staticmethod
    def search_exercises(query: str) -> List[Exercise]:
        """Search exercises by name or muscle group."""
        all_exercises = ExerciseDatabase.get_all_exercises()
        query_lower = query.lower()
        return [
            e
            for e in all_exercises
            if query_lower in e.name.lower()
            or any(query_lower in m.lower() for m in e.muscle_groups)
        ]
