import streamlit as st
import pandas as pd
from recommender import SmartChefRecommender

# Page config
st.set_page_config(
    page_title="SmartChef AI", 
    page_icon="🍳", 
    layout="centered"
)

# Custom CSS for Premium Design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&display=swap');

/* Global Font and Text Color Overrides */
html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    font-family: 'Outfit', sans-serif !important;
    color: #e2e8f0 !important;
}

/* Background gradient styling */
[data-testid="stAppViewContainer"] {
    background-color: #0d0f14 !important;
    background-image: 
        radial-gradient(circle at 10% 20%, rgba(26, 29, 39, 0.8) 0%, rgba(13, 15, 20, 0.95) 90%) !important;
}

/* Elegant Title styling */
.title-container {
    text-align: center;
    padding: 2.5rem 0 1.5rem 0;
}
.main-title {
    font-size: 3.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #FF8008 0%, #FFC837 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
    letter-spacing: -1.5px;
    filter: drop-shadow(0px 4px 10px rgba(255, 128, 8, 0.15));
}
.subtitle {
    font-size: 1.25rem;
    color: #94a3b8;
    font-weight: 400;
}

/* Form container */
.form-card {
    background: rgba(255, 255, 255, 0.03);
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.06);
    padding: 2rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.4);
    margin-bottom: 2rem;
}

/* Labels & text */
div[data-testid="stMarkdownContainer"] p {
    color: #cbd5e1 !important;
}
label[data-testid="stWidgetLabel"] p {
    font-size: 1.05rem !important;
    font-weight: 600 !important;
    color: #e2e8f0 !important;
}

/* Custom button styling */
div.stButton > button {
    background: linear-gradient(135deg, #FF8008 0%, #FFC837 100%);
    color: #ffffff !important;
    border: none;
    padding: 0.8rem 2rem;
    font-size: 1.1rem;
    font-weight: 700;
    border-radius: 50px;
    width: 100%;
    box-shadow: 0 4px 20px rgba(255, 128, 8, 0.35);
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    margin-top: 1rem;
}
div.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(255, 128, 8, 0.55);
    background: linear-gradient(135deg, #ff9124 0%, #ffd052 100%);
}
div.stButton > button:active {
    transform: translateY(1px);
}

/* Style Inputs */
div[data-baseweb="input"] {
    background-color: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 12px !important;
    transition: all 0.3s ease;
}
div[data-baseweb="input"]:focus-within {
    border-color: #FF8008 !important;
    box-shadow: 0 0 0 1px #FF8008 !important;
}
input {
    color: #ffffff !important;
}

/* Dropdown styling */
div[data-baseweb="select"] > div {
    background-color: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 12px !important;
}

/* Recipe Output Card */
.recipe-card {
    background: rgba(255, 255, 255, 0.03);
    border-radius: 24px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 2.5rem;
    margin-top: 2rem;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.55);
    line-height: 1.8;
}

.recipe-card h1, .recipe-card h2, .recipe-card h3, .recipe-card h4 {
    color: #ffffff !important;
    font-weight: 700 !important;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    padding-bottom: 0.5rem;
    margin-top: 1.5rem;
}

.recipe-card p, .recipe-card li {
    color: #cbd5e1 !important;
    font-size: 1.05rem;
}

.recipe-card strong {
    color: #FFC837 !important;
    font-weight: 600;
}

/* Example ingredients chips */
.chip {
    display: inline-block;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 20px;
    padding: 0.25rem 0.9rem;
    font-size: 0.85rem;
    color: #e2e8f0;
    margin: 0.25rem;
    transition: all 0.2s ease;
}
.chip:hover {
    background: rgba(255, 128, 8, 0.1);
    border-color: rgba(255, 128, 8, 0.3);
    color: #ff9124;
}
</style>
""", unsafe_allow_html=True)

# Main Header
st.markdown("""
<div class="title-container">
    <div class="main-title">🍳 SmartChef AI</div>
    <div class="subtitle">Elevate your cooking with personalized AI recipe recommendations</div>
</div>
""", unsafe_allow_html=True)

# Initialize recommender
@st.cache_resource
def get_recommender():
    return SmartChefRecommender()

try:
    model = get_recommender()
except Exception as e:
    st.error(f"Failed to initialize AI recommender. Please check your GEMINI_API_KEY in the .env file. Error: {e}")
    st.stop()

# Load data for example tags
try:
    data = pd.read_csv("data.csv")
    all_ings = set()
    for ing_list in data['ingredients'].dropna().str.split():
        all_ings.update([i.strip(',').lower() for i in ing_list])
    examples = sorted([i for i in all_ings if len(i) > 2])[:12]
except Exception:
    examples = ["chicken", "paneer", "spinach", "tomato", "eggs", "oats", "banana", "beans", "rice", "cucumber"]

# Inputs Form
st.markdown('<div class="form-card">', unsafe_allow_html=True)

ingredients = st.text_input(
    "🛒 Ingredients in your kitchen", 
    placeholder="e.g. chicken, spinach, tomato, garlic, olive oil"
)

# Render ingredient examples
st.markdown("**💡 Popular ingredients you can try:**")
example_chips = "".join([f'<span class="chip">{ex}</span>' for ex in examples])
st.markdown(f"<div>{example_chips}</div>", unsafe_allow_html=True)
st.write("")

goal = st.selectbox(
    "🎯 Your health / nutrition goal",
    options=["weight_loss", "muscle_gain", "maintenance"],
    format_func=lambda x: x.replace('_', ' ').title()
)

st.markdown('</div>', unsafe_allow_html=True)

# Button logic
if st.button("Generate Chef Recipe"):
    if not ingredients.strip():
        st.warning("⚠️ Please enter some ingredients first.")
    else:
        with st.spinner("👨‍🍳 Our SmartChef is designing your recipe..."):
            try:
                recipe_markdown = model.recommend(ingredients, goal)
                
                st.success("🎉 Recipe generated successfully!")
                
                # Show recipe card
                st.markdown(f'<div class="recipe-card">{recipe_markdown}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.error(f"❌ Could not generate recipe. Please verify your internet connection or API key. Error: {e}")
