"""Nutrition guidance and meal suggestions."""

from typing import List
from app.models.schemas import GoalEnum, NutritionTip


class NutritionService:
    """Nutrition guidance service."""

    @staticmethod
    def get_nutrition_tips(goal: GoalEnum) -> List[NutritionTip]:
        """Get nutrition tips customized to user goal."""
        if goal == GoalEnum.WEIGHT_LOSS:
            return [
                NutritionTip(
                    title="Create a Calorie Deficit",
                    description="Aim for a 300-500 calorie daily deficit. This creates sustainable weight loss of 0.5-1 lb per week. Track your intake using apps like MyFitnessPal.",
                    goal=GoalEnum.WEIGHT_LOSS,
                    calorie_target="Deficit of 300-500 calories/day",
                ),
                NutritionTip(
                    title="Increase Protein Intake",
                    description="Eat 0.8-1g of protein per pound of body weight. Protein helps preserve muscle during weight loss and keeps you full longer.",
                    goal=GoalEnum.WEIGHT_LOSS,
                    calorie_target="Protein: 30-35% of calories",
                ),
                NutritionTip(
                    title="Eat Whole Foods",
                    description="Focus on unprocessed foods like chicken, fish, vegetables, whole grains, and legumes. These are more satiating and nutrient-dense.",
                    goal=GoalEnum.WEIGHT_LOSS,
                    calorie_target="80% whole foods minimum",
                ),
                NutritionTip(
                    title="Stay Hydrated",
                    description="Drink at least 8-10 glasses of water daily. Water helps suppress appetite and boosts metabolism slightly.",
                    goal=GoalEnum.WEIGHT_LOSS,
                    calorie_target="2-3 liters daily",
                ),
                NutritionTip(
                    title="Minimize Liquid Calories",
                    description="Avoid sugary drinks, alcohol, and high-calorie beverages. These add calories without satiety and can derail your progress.",
                    goal=GoalEnum.WEIGHT_LOSS,
                    calorie_target="Eliminate liquid calories",
                ),
            ]

        elif goal == GoalEnum.MUSCLE_GAIN:
            return [
                NutritionTip(
                    title="Create a Calorie Surplus",
                    description="Eat 300-500 calories above maintenance. This provides energy for muscle growth and intense training sessions.",
                    goal=GoalEnum.MUSCLE_GAIN,
                    calorie_target="Surplus of 300-500 calories/day",
                ),
                NutritionTip(
                    title="Prioritize Protein",
                    description="Consume 0.8-1.2g of protein per pound of body weight daily. Distribute across 4-5 meals for optimal muscle synthesis.",
                    goal=GoalEnum.MUSCLE_GAIN,
                    calorie_target="Protein: 30-40% of calories",
                ),
                NutritionTip(
                    title="Don't Fear Carbs",
                    description="Carbs fuel workouts and muscle growth. Aim for complex carbs like oats, rice, sweet potatoes. Time them around training.",
                    goal=GoalEnum.MUSCLE_GAIN,
                    calorie_target="Carbs: 40-50% of calories",
                ),
                NutritionTip(
                    title="Include Healthy Fats",
                    description="Get 20-30% of calories from healthy fats (olive oil, nuts, avocados). Essential for hormone production.",
                    goal=GoalEnum.MUSCLE_GAIN,
                    calorie_target="Fats: 20-30% of calories",
                ),
                NutritionTip(
                    title="Eat Post-Workout",
                    description="Consume protein and carbs within 2 hours of training. This triggers muscle protein synthesis and replenishes glycogen.",
                    goal=GoalEnum.MUSCLE_GAIN,
                    calorie_target="30-40g protein + carbs",
                ),
            ]

        elif goal == GoalEnum.GENERAL_FITNESS:
            return [
                NutritionTip(
                    title="Eat at Maintenance",
                    description="Consume calories equal to your daily expenditure. This maintains weight while building strength and endurance.",
                    goal=GoalEnum.GENERAL_FITNESS,
                    calorie_target="At maintenance level",
                ),
                NutritionTip(
                    title="Balanced Macronutrients",
                    description="Aim for balanced macros: 40% carbs, 30% protein, 30% fats. This supports overall health and fitness goals.",
                    goal=GoalEnum.GENERAL_FITNESS,
                    calorie_target="Balanced macros",
                ),
                NutritionTip(
                    title="Diverse Whole Foods",
                    description="Eat a variety of vegetables, fruits, lean proteins, and whole grains. Each provides unique nutrients your body needs.",
                    goal=GoalEnum.GENERAL_FITNESS,
                    calorie_target="Rainbow of foods daily",
                ),
                NutritionTip(
                    title="Consistency Over Perfection",
                    description="Aim for 80% adherence. Allow flexibility for social events and treats. Sustainability is more important than perfection.",
                    goal=GoalEnum.GENERAL_FITNESS,
                    calorie_target="80% adherence rule",
                ),
                NutritionTip(
                    title="Track Your Progress",
                    description="Keep a food journal or use tracking apps. Awareness helps you identify patterns and make adjustments as needed.",
                    goal=GoalEnum.GENERAL_FITNESS,
                    calorie_target="Daily tracking",
                ),
            ]

        else:  # FLEXIBILITY_MOBILITY
            return [
                NutritionTip(
                    title="Anti-Inflammatory Foods",
                    description="Consume foods rich in omega-3s like fatty fish, flaxseed, walnuts. These reduce inflammation and aid recovery.",
                    goal=GoalEnum.FLEXIBILITY_MOBILITY,
                    calorie_target="Include omega-3 sources",
                ),
                NutritionTip(
                    title="Support Joint Health",
                    description="Include collagen-rich foods (bone broth) and foods high in vitamin C. These support connective tissue repair.",
                    goal=GoalEnum.FLEXIBILITY_MOBILITY,
                    calorie_target="Joint-supporting foods",
                ),
                NutritionTip(
                    title="Stay Hydrated",
                    description="Proper hydration lubricates joints and aids flexibility. Aim for 3+ liters daily.",
                    goal=GoalEnum.FLEXIBILITY_MOBILITY,
                    calorie_target="3+ liters daily",
                ),
                NutritionTip(
                    title="Include Minerals",
                    description="Magnesium and zinc support muscle recovery. Get them from nuts, seeds, dark leafy greens, and legumes.",
                    goal=GoalEnum.FLEXIBILITY_MOBILITY,
                    calorie_target="Mineral-rich foods",
                ),
                NutritionTip(
                    title="Light, Balanced Meals",
                    description="Eat smaller, balanced meals to maintain stable energy. This supports consistent stretching and mobility work.",
                    goal=GoalEnum.FLEXIBILITY_MOBILITY,
                    calorie_target="Balanced portions",
                ),
            ]

    @staticmethod
    def get_meal_suggestion(goal: GoalEnum, meal_type: str = "lunch") -> str:
        """Get a meal suggestion based on goal and meal type."""
        meal_suggestions = {
            GoalEnum.WEIGHT_LOSS: {
                "breakfast": "Greek yogurt with berries and granola (300 cal)",
                "lunch": "Grilled chicken breast with quinoa and steamed broccoli (400 cal)",
                "dinner": "Baked salmon with sweet potato and green beans (450 cal)",
                "snack": "Apple with almond butter or protein shake (150-200 cal)",
            },
            GoalEnum.MUSCLE_GAIN: {
                "breakfast": "Oats with banana, protein powder, and peanut butter (500 cal)",
                "lunch": "Chicken rice bowl with mixed vegetables and olive oil (600 cal)",
                "dinner": "Beef steak with white rice and asparagus (700 cal)",
                "snack": "Protein shake with oats or protein bars (300-400 cal)",
            },
            GoalEnum.GENERAL_FITNESS: {
                "breakfast": "Scrambled eggs with whole wheat toast and avocado (400 cal)",
                "lunch": "Turkey sandwich with vegetables and side salad (450 cal)",
                "dinner": "Chicken with brown rice and mixed vegetables (500 cal)",
                "snack": "Fruit, nuts, or yogurt (150-250 cal)",
            },
            GoalEnum.FLEXIBILITY_MOBILITY: {
                "breakfast": "Smoothie with berries, spinach, and chia seeds (350 cal)",
                "lunch": "Vegetable soup with whole grain bread (400 cal)",
                "dinner": "Baked salmon with roasted vegetables (500 cal)",
                "snack": "Herbal tea with fruit or almonds (100-150 cal)",
            },
        }

        return meal_suggestions.get(goal, {}).get(
            meal_type.lower(), "Consult a nutritionist for personalized recommendations"
        )
