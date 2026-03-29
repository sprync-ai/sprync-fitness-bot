"""Workout plan generation logic."""

from typing import List
from app.models.schemas import (
    WorkoutPlan,
    WorkoutSession,
    WorkoutExercise,
    GoalEnum,
    LevelEnum,
    EquipmentEnum,
)
from app.services.exercises import ExerciseDatabase


class WorkoutPlanGenerator:
    """Generate personalized workout plans."""

    @staticmethod
    def generate_plan(
        goal: GoalEnum, level: LevelEnum, equipment: EquipmentEnum
    ) -> WorkoutPlan:
        """Generate a complete 5-day workout plan."""
        if goal == GoalEnum.WEIGHT_LOSS:
            return WorkoutPlanGenerator._generate_weight_loss_plan(level, equipment)
        elif goal == GoalEnum.MUSCLE_GAIN:
            return WorkoutPlanGenerator._generate_muscle_gain_plan(level, equipment)
        elif goal == GoalEnum.GENERAL_FITNESS:
            return WorkoutPlanGenerator._generate_general_fitness_plan(level, equipment)
        else:  # FLEXIBILITY_MOBILITY
            return WorkoutPlanGenerator._generate_flexibility_plan(level, equipment)

    @staticmethod
    def _generate_weight_loss_plan(
        level: LevelEnum, equipment: EquipmentEnum
    ) -> WorkoutPlan:
        """Generate weight loss focused plan."""
        sessions = [
            WorkoutSession(
                day="Monday",
                goal_focus="Upper Body Cardio",
                duration_minutes=45,
                warm_up="5 minutes light cardio and dynamic stretches",
                exercises=[
                    WorkoutExercise(
                        exercise_id="jumping_jacks",
                        name="Jumping Jacks",
                        sets=3,
                        reps=20,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="push_ups",
                        name="Push-ups",
                        sets=3,
                        reps=12,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="mountain_climbers",
                        name="Mountain Climbers",
                        sets=3,
                        reps=15,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="bicep_curls",
                        name="Dumbbell Bicep Curls",
                        sets=3,
                        reps=15,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="burpees",
                        name="Burpees",
                        sets=3,
                        reps=10,
                        rest_seconds=60,
                    ),
                ],
                cool_down="5 minutes light stretching and deep breathing",
                estimated_calories=350,
            ),
            WorkoutSession(
                day="Tuesday",
                goal_focus="Full Body HIIT",
                duration_minutes=40,
                warm_up="3 minutes light jogging in place and arm circles",
                exercises=[
                    WorkoutExercise(
                        exercise_id="squats",
                        name="Bodyweight Squats",
                        sets=4,
                        reps=20,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="high_knees",
                        name="High Knees",
                        sets=4,
                        reps=30,
                        duration_seconds=30,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="tricep_dips",
                        name="Tricep Dips",
                        sets=3,
                        reps=12,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="jump_rope",
                        name="Jump Rope",
                        sets=4,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=15,
                    ),
                ],
                cool_down="5 minutes walking and stretching",
                estimated_calories=380,
            ),
            WorkoutSession(
                day="Wednesday",
                goal_focus="Lower Body + Cardio",
                duration_minutes=45,
                warm_up="5 minutes light cardio and leg swings",
                exercises=[
                    WorkoutExercise(
                        exercise_id="lunges",
                        name="Walking Lunges",
                        sets=3,
                        reps=12,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="calf_raises",
                        name="Calf Raises",
                        sets=3,
                        reps=20,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="mountain_climbers",
                        name="Mountain Climbers",
                        sets=4,
                        reps=15,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="leg_raises",
                        name="Leg Raises",
                        sets=3,
                        reps=12,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="burpees",
                        name="Burpees",
                        sets=3,
                        reps=8,
                        rest_seconds=60,
                    ),
                ],
                cool_down="5 minutes quad and hamstring stretches",
                estimated_calories=320,
            ),
            WorkoutSession(
                day="Thursday",
                goal_focus="Core + Full Body",
                duration_minutes=40,
                warm_up="3 minutes light cardio",
                exercises=[
                    WorkoutExercise(
                        exercise_id="planks",
                        name="Plank",
                        sets=3,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="bicycle_crunches",
                        name="Bicycle Crunches",
                        sets=3,
                        reps=20,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="high_knees",
                        name="High Knees",
                        sets=4,
                        duration_seconds=30,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="push_ups",
                        name="Push-ups",
                        sets=3,
                        reps=15,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="jumping_jacks",
                        name="Jumping Jacks",
                        sets=3,
                        reps=25,
                        rest_seconds=20,
                    ),
                ],
                cool_down="5 minutes stretching",
                estimated_calories=300,
            ),
            WorkoutSession(
                day="Friday",
                goal_focus="Active Recovery + Stretching",
                duration_minutes=30,
                warm_up="2 minutes light walking",
                exercises=[
                    WorkoutExercise(
                        exercise_id="child_pose",
                        name="Child's Pose",
                        sets=1,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=0,
                    ),
                    WorkoutExercise(
                        exercise_id="cat_cow_stretch",
                        name="Cat-Cow Stretch",
                        sets=2,
                        reps=10,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="quad_stretch",
                        name="Quad Stretch",
                        sets=2,
                        duration_seconds=30,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="hamstring_stretch",
                        name="Hamstring Stretch",
                        sets=2,
                        duration_seconds=30,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="shoulder_rolls",
                        name="Shoulder Rolls",
                        sets=2,
                        reps=10,
                        rest_seconds=20,
                    ),
                ],
                cool_down="5 minutes deep breathing",
                estimated_calories=80,
            ),
        ]

        return WorkoutPlan(
            plan_name="Weight Loss Accelerator",
            description="High-intensity, cardio-focused plan to burn maximum calories while preserving muscle. Includes HIIT sessions and active recovery.",
            goal=GoalEnum.WEIGHT_LOSS,
            level=level,
            equipment=equipment,
            duration_weeks=4,
            sessions_per_week=5,
            total_weekly_calories=1430,
            sessions=sessions,
        )

    @staticmethod
    def _generate_muscle_gain_plan(
        level: LevelEnum, equipment: EquipmentEnum
    ) -> WorkoutPlan:
        """Generate muscle gain focused plan."""
        sessions = [
            WorkoutSession(
                day="Monday",
                goal_focus="Chest and Triceps",
                duration_minutes=60,
                warm_up="5 minutes light cardio and arm circles",
                exercises=[
                    WorkoutExercise(
                        exercise_id="push_ups",
                        name="Push-ups",
                        sets=4,
                        reps=10,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="dumbbell_press",
                        name="Dumbbell Shoulder Press",
                        sets=4,
                        reps=8,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="tricep_dips",
                        name="Tricep Dips",
                        sets=3,
                        reps=8,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="bicep_curls",
                        name="Dumbbell Bicep Curls",
                        sets=3,
                        reps=10,
                        rest_seconds=75,
                    ),
                ],
                cool_down="5 minutes chest and shoulder stretches",
                estimated_calories=280,
            ),
            WorkoutSession(
                day="Tuesday",
                goal_focus="Back and Biceps",
                duration_minutes=60,
                warm_up="5 minutes light cardio and shoulder rolls",
                exercises=[
                    WorkoutExercise(
                        exercise_id="pull_ups",
                        name="Pull-ups",
                        sets=4,
                        reps=6,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="barbell_rows",
                        name="Barbell Rows",
                        sets=4,
                        reps=8,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="lat_pulldown",
                        name="Lat Pulldown",
                        sets=3,
                        reps=10,
                        rest_seconds=75,
                    ),
                    WorkoutExercise(
                        exercise_id="bicep_curls",
                        name="Dumbbell Bicep Curls",
                        sets=3,
                        reps=10,
                        rest_seconds=75,
                    ),
                ],
                cool_down="5 minutes back and shoulder stretches",
                estimated_calories=270,
            ),
            WorkoutSession(
                day="Wednesday",
                goal_focus="Legs (Quads Focus)",
                duration_minutes=60,
                warm_up="5 minutes light cardio and leg swings",
                exercises=[
                    WorkoutExercise(
                        exercise_id="barbell_squats",
                        name="Barbell Back Squats",
                        sets=4,
                        reps=8,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="leg_press",
                        name="Leg Press",
                        sets=3,
                        reps=10,
                        rest_seconds=80,
                    ),
                    WorkoutExercise(
                        exercise_id="leg_curls",
                        name="Leg Curls",
                        sets=3,
                        reps=10,
                        rest_seconds=75,
                    ),
                    WorkoutExercise(
                        exercise_id="calf_raises",
                        name="Calf Raises",
                        sets=3,
                        reps=15,
                        rest_seconds=60,
                    ),
                ],
                cool_down="5 minutes quad and hamstring stretches",
                estimated_calories=310,
            ),
            WorkoutSession(
                day="Thursday",
                goal_focus="Shoulder and Core",
                duration_minutes=50,
                warm_up="5 minutes light cardio",
                exercises=[
                    WorkoutExercise(
                        exercise_id="dumbbell_press",
                        name="Dumbbell Shoulder Press",
                        sets=4,
                        reps=8,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="planks",
                        name="Plank",
                        sets=3,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="side_plank",
                        name="Side Plank",
                        sets=3,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="pallof_press",
                        name="Pallof Press",
                        sets=3,
                        reps=10,
                        rest_seconds=60,
                    ),
                ],
                cool_down="5 minutes stretching",
                estimated_calories=220,
            ),
            WorkoutSession(
                day="Friday",
                goal_focus="Legs (Glute/Hamstring Focus)",
                duration_minutes=55,
                warm_up="5 minutes light cardio",
                exercises=[
                    WorkoutExercise(
                        exercise_id="deadlifts",
                        name="Barbell Deadlifts",
                        sets=4,
                        reps=6,
                        rest_seconds=90,
                    ),
                    WorkoutExercise(
                        exercise_id="lunges",
                        name="Walking Lunges",
                        sets=3,
                        reps=10,
                        rest_seconds=75,
                    ),
                    WorkoutExercise(
                        exercise_id="leg_curls",
                        name="Leg Curls",
                        sets=3,
                        reps=12,
                        rest_seconds=75,
                    ),
                    WorkoutExercise(
                        exercise_id="calf_raises",
                        name="Calf Raises",
                        sets=3,
                        reps=15,
                        rest_seconds=60,
                    ),
                ],
                cool_down="5 minutes hamstring and glute stretches",
                estimated_calories=320,
            ),
        ]

        return WorkoutPlan(
            plan_name="Hypertrophy Powerhouse",
            description="Progressive strength and muscle building plan. Features heavy compound lifts with lower reps and longer rest periods for maximum muscle growth.",
            goal=GoalEnum.MUSCLE_GAIN,
            level=level,
            equipment=equipment,
            duration_weeks=4,
            sessions_per_week=5,
            total_weekly_calories=1400,
            sessions=sessions,
        )

    @staticmethod
    def _generate_general_fitness_plan(
        level: LevelEnum, equipment: EquipmentEnum
    ) -> WorkoutPlan:
        """Generate general fitness plan."""
        sessions = [
            WorkoutSession(
                day="Monday",
                goal_focus="Full Body Strength",
                duration_minutes=50,
                warm_up="5 minutes light cardio",
                exercises=[
                    WorkoutExercise(
                        exercise_id="squats",
                        name="Bodyweight Squats",
                        sets=3,
                        reps=15,
                        rest_seconds=60,
                    ),
                    WorkoutExercise(
                        exercise_id="push_ups",
                        name="Push-ups",
                        sets=3,
                        reps=12,
                        rest_seconds=60,
                    ),
                    WorkoutExercise(
                        exercise_id="lunges",
                        name="Walking Lunges",
                        sets=3,
                        reps=12,
                        rest_seconds=60,
                    ),
                    WorkoutExercise(
                        exercise_id="planks",
                        name="Plank",
                        sets=3,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=45,
                    ),
                ],
                cool_down="5 minutes stretching",
                estimated_calories=250,
            ),
            WorkoutSession(
                day="Tuesday",
                goal_focus="Cardio and Core",
                duration_minutes=40,
                warm_up="3 minutes light jogging",
                exercises=[
                    WorkoutExercise(
                        exercise_id="jumping_jacks",
                        name="Jumping Jacks",
                        sets=3,
                        reps=20,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="mountain_climbers",
                        name="Mountain Climbers",
                        sets=3,
                        reps=20,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="bicycle_crunches",
                        name="Bicycle Crunches",
                        sets=3,
                        reps=20,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="high_knees",
                        name="High Knees",
                        sets=3,
                        duration_seconds=30,
                        reps=0,
                        rest_seconds=30,
                    ),
                ],
                cool_down="5 minutes walking and breathing",
                estimated_calories=280,
            ),
            WorkoutSession(
                day="Wednesday",
                goal_focus="Upper Body + HIIT",
                duration_minutes=45,
                warm_up="5 minutes light cardio",
                exercises=[
                    WorkoutExercise(
                        exercise_id="push_ups",
                        name="Push-ups",
                        sets=3,
                        reps=12,
                        rest_seconds=60,
                    ),
                    WorkoutExercise(
                        exercise_id="bicep_curls",
                        name="Dumbbell Bicep Curls",
                        sets=3,
                        reps=12,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="burpees",
                        name="Burpees",
                        sets=3,
                        reps=10,
                        rest_seconds=60,
                    ),
                    WorkoutExercise(
                        exercise_id="tricep_dips",
                        name="Tricep Dips",
                        sets=3,
                        reps=10,
                        rest_seconds=60,
                    ),
                ],
                cool_down="5 minutes stretching",
                estimated_calories=240,
            ),
            WorkoutSession(
                day="Thursday",
                goal_focus="Active Recovery + Mobility",
                duration_minutes=35,
                warm_up="3 minutes easy walking",
                exercises=[
                    WorkoutExercise(
                        exercise_id="child_pose",
                        name="Child's Pose",
                        sets=2,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="downward_dog",
                        name="Downward Dog",
                        sets=2,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="cat_cow_stretch",
                        name="Cat-Cow Stretch",
                        sets=2,
                        reps=10,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="quad_stretch",
                        name="Quad Stretch",
                        sets=2,
                        duration_seconds=30,
                        reps=0,
                        rest_seconds=20,
                    ),
                ],
                cool_down="5 minutes relaxation breathing",
                estimated_calories=100,
            ),
            WorkoutSession(
                day="Friday",
                goal_focus="Full Body Conditioning",
                duration_minutes=45,
                warm_up="5 minutes light cardio",
                exercises=[
                    WorkoutExercise(
                        exercise_id="squats",
                        name="Bodyweight Squats",
                        sets=3,
                        reps=15,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="push_ups",
                        name="Push-ups",
                        sets=3,
                        reps=12,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="jump_rope",
                        name="Jump Rope",
                        sets=3,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="crunches",
                        name="Ab Crunches",
                        sets=3,
                        reps=15,
                        rest_seconds=45,
                    ),
                ],
                cool_down="5 minutes cool-down stretches",
                estimated_calories=230,
            ),
        ]

        return WorkoutPlan(
            plan_name="Balanced Fitness Builder",
            description="Balanced approach combining strength, cardio, and flexibility. Perfect for overall fitness improvement with flexibility for rest and recovery.",
            goal=GoalEnum.GENERAL_FITNESS,
            level=level,
            equipment=equipment,
            duration_weeks=4,
            sessions_per_week=5,
            total_weekly_calories=1100,
            sessions=sessions,
        )

    @staticmethod
    def _generate_flexibility_plan(
        level: LevelEnum, equipment: EquipmentEnum
    ) -> WorkoutPlan:
        """Generate flexibility and mobility plan."""
        sessions = [
            WorkoutSession(
                day="Monday",
                goal_focus="Full Body Mobility",
                duration_minutes=45,
                warm_up="3 minutes easy walking",
                exercises=[
                    WorkoutExercise(
                        exercise_id="cat_cow_stretch",
                        name="Cat-Cow Stretch",
                        sets=2,
                        reps=15,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="downward_dog",
                        name="Downward Dog",
                        sets=2,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="quad_stretch",
                        name="Quad Stretch",
                        sets=2,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="hamstring_stretch",
                        name="Hamstring Stretch",
                        sets=2,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=30,
                    ),
                ],
                cool_down="5 minutes relaxation",
                estimated_calories=80,
            ),
            WorkoutSession(
                day="Tuesday",
                goal_focus="Upper Body Flexibility",
                duration_minutes=40,
                warm_up="3 minutes light movement",
                exercises=[
                    WorkoutExercise(
                        exercise_id="shoulder_rolls",
                        name="Shoulder Rolls",
                        sets=2,
                        reps=15,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="child_pose",
                        name="Child's Pose",
                        sets=2,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="downward_dog",
                        name="Downward Dog",
                        sets=2,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="quad_stretch",
                        name="Quad Stretch",
                        sets=2,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=20,
                    ),
                ],
                cool_down="5 minutes deep breathing",
                estimated_calories=70,
            ),
            WorkoutSession(
                day="Wednesday",
                goal_focus="Lower Body Flexibility",
                duration_minutes=40,
                warm_up="3 minutes easy walking",
                exercises=[
                    WorkoutExercise(
                        exercise_id="hamstring_stretch",
                        name="Hamstring Stretch",
                        sets=3,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="quad_stretch",
                        name="Quad Stretch",
                        sets=3,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="calf_raises",
                        name="Calf Raises",
                        sets=2,
                        reps=15,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="child_pose",
                        name="Child's Pose",
                        sets=2,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=20,
                    ),
                ],
                cool_down="5 minutes stretching",
                estimated_calories=60,
            ),
            WorkoutSession(
                day="Thursday",
                goal_focus="Core Stability",
                duration_minutes=35,
                warm_up="3 minutes light movement",
                exercises=[
                    WorkoutExercise(
                        exercise_id="planks",
                        name="Plank",
                        sets=2,
                        duration_seconds=45,
                        reps=0,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="side_plank",
                        name="Side Plank",
                        sets=2,
                        duration_seconds=30,
                        reps=0,
                        rest_seconds=45,
                    ),
                    WorkoutExercise(
                        exercise_id="dead_bug",
                        name="Dead Bug",
                        sets=2,
                        reps=12,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="russian_twists",
                        name="Russian Twists",
                        sets=2,
                        reps=20,
                        rest_seconds=30,
                    ),
                ],
                cool_down="5 minutes relaxation",
                estimated_calories=90,
            ),
            WorkoutSession(
                day="Friday",
                goal_focus="Comprehensive Stretching",
                duration_minutes=50,
                warm_up="5 minutes easy movement",
                exercises=[
                    WorkoutExercise(
                        exercise_id="downward_dog",
                        name="Downward Dog",
                        sets=2,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=30,
                    ),
                    WorkoutExercise(
                        exercise_id="child_pose",
                        name="Child's Pose",
                        sets=2,
                        duration_seconds=90,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="cat_cow_stretch",
                        name="Cat-Cow Stretch",
                        sets=2,
                        reps=15,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="hamstring_stretch",
                        name="Hamstring Stretch",
                        sets=2,
                        duration_seconds=60,
                        reps=0,
                        rest_seconds=20,
                    ),
                    WorkoutExercise(
                        exercise_id="shoulder_rolls",
                        name="Shoulder Rolls",
                        sets=2,
                        reps=20,
                        rest_seconds=20,
                    ),
                ],
                cool_down="10 minutes meditation and breathing",
                estimated_calories=100,
            ),
        ]

        return WorkoutPlan(
            plan_name="Flexibility and Mobility Master",
            description="Comprehensive flexibility program focusing on stretching, mobility, and core stability. Ideal for recovery, injury prevention, and long-term joint health.",
            goal=GoalEnum.FLEXIBILITY_MOBILITY,
            level=level,
            equipment=equipment,
            duration_weeks=4,
            sessions_per_week=5,
            total_weekly_calories=400,
            sessions=sessions,
        )
