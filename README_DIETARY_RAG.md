# Dietary Recommendation Engine with LangChain & Gemini

A powerful AI-driven dietary recommendation system that provides personalized, actionable dietary improvements to clients based on their health conditions, allergies, fitness goals, and current eating habits.

## 🎯 Key Features

- **Client Profile Management**: Store and manage client health information
- **Dietary Guidelines Storage**: Upload reference guidelines for different health conditions
- **LangChain Tool Integration**: Uses LangChain agents with specialized tools for:
  - Fetching relevant dietary guidelines
  - Analyzing diet quality
  - Generating meal suggestions
  - Creating actionable meal plans
- **AI-Powered Recommendations**: Gemini Pro generates personalized dietary plans
- **Actionable Plans**: Structured daily actions, weekly goals, and food recommendations
- **Query History**: Track all generated recommendations

## 🛠 Tech Stack

- **Backend**: Django 5.0
- **AI/LLM**: Google Gemini Pro
- **Agent Framework**: LangChain
- **Database**: SQLite
- **Frontend**: Bootstrap 5

## 📋 Prerequisites

- Python 3.8+
- Google Gemini API key: [Get here](https://makersuite.google.com/app/apikey)

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment

Create `.env` file:
```env
GEMINI_API_KEY=your_gemini_api_key_here
SECRET_KEY=your-secret-key-here
DEBUG=True
```

### 3. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Start Server

```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

## 📖 How to Use

### Step 1: Add Dietary Guidelines

1. Go to **Guidelines** → **Add Guidelines**
2. Enter title (e.g., "Diabetic Diet Guidelines")
3. Select category (e.g., Diabetes, Weight Loss, Heart Health)
4. Paste comprehensive dietary guidelines
5. Click "Add Guideline"

**Example Guidelines Content:**
```
Diabetic Diet Guidelines:
- Focus on whole grains and fiber-rich foods
- Limit refined sugars and processed foods
- Include lean proteins at each meal
- Eat vegetables and fruits in controlled portions
- Avoid sugary drinks and desserts
- Monitor portion sizes
- Eat at regular meal times
```

### Step 2: Create Client Profile

1. Go to **Clients** → **Add Client**
2. Enter client information:
   - Name
   - Age
   - Health conditions (e.g., "Diabetes, Hypertension")
   - Allergies (e.g., "Peanuts, Gluten")
   - Fitness goals (e.g., "Weight loss, Better energy")
   - Current eating habits
3. Click "Save Client"

### Step 3: Generate Recommendations

1. Click on a client's name
2. Click "Generate Plan" button
3. System will:
   - Fetch relevant guidelines
   - Analyze current diet quality
   - Generate personalized meal suggestions
   - Create an actionable dietary plan
4. View the generated recommendations with actionable items

## 🔧 API Tools Available to LangChain

The system provides 4 specialized tools to the LangChain agent:

### 1. **FetchDietaryGuidelines**
   - Searches for relevant guidelines by health condition
   - Returns top 3 matching guidelines

### 2. **AnalyzeDietQuality**
   - Evaluates nutritional balance of current diet
   - Identifies deficiencies and improvements needed

### 3. **GenerateMealSuggestions**
   - Creates practical meal suggestions
   - Considers allergies and health conditions
   - Provides 5 actionable meal ideas

### 4. **CreateActionPlan**
   - Converts recommendations into structured JSON
   - Includes daily actions, weekly goals, foods to avoid/emphasize

## 📊 Data Models

### ClientProfile
- Name, Age
- Health Conditions
- Allergies
- Fitness Goals
- Current Diet
- Created/Updated timestamps

### DietaryGuidelines
- Title
- Category
- Content
- Created timestamp

### DietaryRecommendation
- Client (FK)
- Recommendations
- Action Items
- Created timestamp

## 🎨 Admin Panel

Access at: **http://127.0.0.1:8000/admin/**

Default credentials:
- Create a superuser: `python manage.py createsuperuser`

## 📝 Example Workflow

```
1. Add "Diabetic Diet Guidelines" to system
2. Create client "John Doe", age 45, with diabetes
3. Enter John's current diet: "High carbs, frequent takeout, minimal exercise"
4. Click "Generate Plan"
5. System uses LangChain tools to:
   - Fetch diabetic guidelines
   - Analyze John's diet
   - Generate meal suggestions for diabetics
   - Create actionable plan
6. View personalized recommendations with:
   - Daily actions to implement
   - Weekly goals
   - Foods to emphasize (whole grains, vegetables)
   - Foods to avoid (refined sugars, fried foods)
   - Supplements to consider
```

## 🔄 LangChain Agent Flow

```
User Query → LangChain Agent
    ↓
Agent analyzes using available tools:
- Fetch Guidelines
- Analyze Diet
- Generate Meals
- Create Action Plan
    ↓
Agent synthesizes information
    ↓
Gemini generates final recommendations
    ↓
Recommendations saved to database
```

## 💡 Tips

- **Detailed Guidelines**: The more detailed your dietary guidelines, the better recommendations
- **Complete Client Info**: Provide complete health and dietary info for best results
- **Multiple Plans**: Generate multiple plans for same client to see variations
- **Regular Updates**: Update client profiles as their goals/conditions change

## 🛠 Configuration

### Adjust Model Temperature
Edit `rag_app/rag_service.py`:
```python
self.llm = GoogleGenerativeAI(
    model="gemini-pro",
    google_api_key=settings.GEMINI_API_KEY,
    temperature=0.7  # Lower = more focused, Higher = more creative
)
```

### Change Number of Tool Results
In `_setup_tools()` method:
```python
guidelines = DietaryGuidelines.objects.filter(...).values_list('content', flat=True)
if guidelines:
    return "\n".join(guidelines[:3])  # Adjust [:3] to [:5] for more guidelines
```

## 🚨 Troubleshooting

### "GEMINI_API_KEY not found"
- Create `.env` file with your API key
- Restart the server

### "ChromaDB errors"
- Not needed for this version (removed for simplicity)
- If needed, reinstall: `pip install chromadb`

### "Port 8000 already in use"
```bash
python manage.py runserver 8001
```

### LangChain agent not responding
- Check GEMINI_API_KEY is valid
- Ensure internet connection
- Check Django logs for errors

## 📚 Customization

### Add More Tools
Extend `_setup_tools()` in `rag_service.py` to add custom analysis tools

### Custom Recommendations Format
Modify `_extract_action_plan()` to change JSON structure

### Different LLM Model
Change model in `DietaryRAGService.__init__()`:
```python
self.llm = GoogleGenerativeAI(model="gemini-pro-vision")  # For image analysis
```

## 📄 License

Open source - Feel free to use and modify

## 🤝 Support

For issues or questions, check:
1. Django logs: `python manage.py runserver --verbosity=2`
2. Gemini API status: https://status.cloud.google.com/
3. LangChain docs: https://python.langchain.com/

---

**Happy Recommending! 🥗💪**

