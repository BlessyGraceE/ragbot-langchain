# Quick Start - Dietary Recommendation Engine

Get your dietary AI recommendation system running in 5 minutes!

## ⚡ Super Quick Setup

### 1. Install & Setup (2 minutes)

```bash
# Make sure you're in the project folder
cd C:\Users\bless\OneDrive\Desktop\rag

# Install dependencies (if not already done)
pip install -r requirements.txt

# Create migrations
python manage.py makemigrations
python manage.py migrate
```

### 2. Add Your Gemini API Key

Edit `.env` file (or create if doesn't exist):
```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
SECRET_KEY=django-insecure-dietary-key
DEBUG=True
```

Get your free API key: https://makersuite.google.com/app/apikey

### 3. Start Server (1 minute)

```bash
python manage.py runserver
```

Open: **http://127.0.0.1:8000/**

## 🎯 First Test Run (2 minutes)

### Step 1: Add a Guideline

1. Click **"Add Guidelines"** in navbar
2. Fill in:
   - **Title**: `Healthy Weight Loss Plan`
   - **Category**: `Weight Loss`
   - **Content**: Copy and paste this:

```
Healthy Weight Loss Guidelines:

FOODS TO EMPHASIZE:
- Lean proteins: chicken, fish, tofu, eggs
- Whole grains: brown rice, oats, whole wheat bread
- Vegetables: broccoli, spinach, carrots, peppers
- Fruits: apples, berries, oranges (moderate portions)
- Healthy fats: avocado, olive oil, nuts (small portions)

FOODS TO AVOID:
- Sugary drinks and alcohol
- Fried foods and fast food
- White bread and refined carbs
- Processed snacks and candy
- High-fat dairy products

MEAL GUIDELINES:
- Eat 3 balanced meals and 1-2 snacks per day
- Protein + vegetables + whole grain at each meal
- Drink 8 glasses of water daily
- Eat slowly and mindfully
- No eating within 3 hours of bedtime

DAILY TARGETS:
- Calories: 1800-2000 (adjust based on activity)
- Protein: 100-120g
- Fiber: 25-30g
- Fat: 50-60g (mostly unsaturated)
```

3. Click **"Add Guideline"**

### Step 2: Create a Client

1. Click **"Add Client"** in navbar
2. Fill in:
   - **Name**: `Sarah`
   - **Age**: `32`
   - **Health Conditions**: `None`
   - **Allergies**: `None`
   - **Fitness Goals**: `Lose 20 pounds, improve energy`
   - **Current Diet**: 
```
Usually eat:
- Breakfast: Bagel with cream cheese
- Lunch: Fast food burger and fries
- Dinner: Pizza or takeout
- Snacks: Soda and chips
- Exercise: Sedentary, office job
```

3. Click **"Save Client"**

### Step 3: Generate Recommendations

1. Click on **"Sarah"** in the client list
2. Click the big **"Generate Plan"** button
3. Wait 30 seconds while AI analyzes...
4. View the personalized recommendations!

## 📊 What You'll See

The system will generate:

✅ **Personalized Recommendations**
- Analysis of current diet
- Specific meal suggestions
- Nutrition guidance

✅ **Actionable Items**
```json
{
  "daily_actions": [
    "Replace morning bagel with oatmeal",
    "Pack a salad with grilled chicken for lunch",
    "Drink 3 liters of water throughout day"
  ],
  "weekly_goals": [
    "Cook 3 healthy dinners at home",
    "Walk 30 minutes daily"
  ],
  "foods_to_avoid": ["Soda", "Fried foods", "Candy"],
  "foods_to_emphasize": ["Vegetables", "Lean proteins", "Whole grains"]
}
```

## 🎮 Admin Panel

View all data at: **http://127.0.0.1:8000/admin/**

Create admin user:
```bash
python manage.py createsuperuser
```

Then login with your credentials.

## 🎨 Next Steps

### Add More Clients
- Create profiles for different clients
- Generate plans for different goals (weight loss, muscle gain, diabetes management)

### Add More Guidelines
- Diabetes Guidelines
- Heart Health Guidelines
- Muscle Gain Guidelines
- Allergy-Specific Guidelines

### Test Different Scenarios
- Client with allergies → See allergy-safe recommendations
- Client with multiple conditions → See comprehensive plans
- Client with specific goals → See tailored suggestions

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `GEMINI_API_KEY not set` | Add it to `.env` file |
| `Port 8000 in use` | Run `python manage.py runserver 8001` |
| Generation takes too long | Check internet, verify API key is valid |
| No recommendations generated | Check Django logs: `python manage.py runserver --verbosity=2` |

## 📞 Support

- Check README_DIETARY_RAG.md for full documentation
- Review Django error messages in terminal
- Verify Gemini API key works: https://makersuite.google.com/app/apikey

## 🚀 You're Ready!

Your dietary recommendation system is now running! Start creating client profiles and generating personalized dietary plans with AI.

---

**Happy health coaching! 🥗💪**

