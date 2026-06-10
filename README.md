# 🍳 SmartChef AI

SmartChef AI is an intelligent food recommendation system that suggests healthy recipes based on the user's available ingredients and fitness goals.  
It simulates real-world AI product behavior using rule-based intelligence and data-driven filtering.

---

## 🚀 Features

- Ingredient-based recipe recommendation
- Health goal–based filtering (weight loss, muscle gain, maintenance)
- Smart typo handling (e.g., *panner → paneer*)
- Fallback suggestions when perfect matches are not found
- Clean and interactive UI built with Streamlit
- Scalable backend logic designed for ML integration

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Frontend:** Streamlit  
- **Backend Logic:** Python + Pandas  
- **Database:** CSV (can be upgraded to PostgreSQL)  
- **AI Logic:** Rule-based recommendation system  

---

## 📂 Project Structure
smartchef_ai/
│
├── app.py # Streamlit frontend
├── recommender.py # Recommendation engine logic
├── data.csv # Recipe dataset
├── requirements.txt # Project dependencies
└── README.md # Project documentation 

---

## ⚙️ How It Works

1. User enters available ingredients (comma-separated).
2. User selects a health goal.
3. System normalizes ingredients to handle typos.
4. Recipes are filtered based on:
   - Perfect match (ingredients + goal)
   - Ingredient-only match
   - Goal-only match
5. Results are displayed with cooking steps and nutrition details.

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone <your-github-repo-link>
cd smartchef_ai

Install dependencies
pip install -r requirements.txt

Run the application
streamlit run app.py
