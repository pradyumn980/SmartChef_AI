import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables
load_dotenv()

class SmartChefRecommender:
    def __init__(self, data=None):
        self.data = data
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY environment variable is not set. Please set it in your .env file.")
            
        # Initialize the LLM
        self.llm = ChatGoogleGenerativeAI(api_key=self.api_key, model="gemini-2.5-flash")
        
        # Define the prompt template
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", (
                "You are an experienced and professional chef. Your goal is to suggest delicious, "
                "creative, and easy-to-follow recipes based on the ingredients provided by the user "
                "and their health goal. Make sure the recipes are healthy and align well with their goal "
                "(e.g., high protein for muscle gain, low calorie/macro-conscious for weight loss, balanced for maintenance).\n\n"
                "Provide the recipe in clear markdown format. Start with a catchy title, followed by prep time, "
                "cook time, ingredients list (highlighting the user's input ingredients and any extra common kitchen staples), "
                "step-by-step instructions, and a detailed nutritional estimation (Calories, Protein, Carbs, Fat)."
            )),
            ("user", "Ingredients available: {ingredients}\nHealth Goal: {goal}")
        ])
        
        self.chain = self.prompt | self.llm

    def recommend(self, ingredients, goal):
        response = self.chain.invoke({"ingredients": ingredients, "goal": goal})
        return response.content

# Example usage
if __name__ == "__main__":
    try:
        recommender = SmartChefRecommender()
        print("Testing SmartChefRecommender with chicken and weight_loss...")
        result = recommender.recommend("chicken, spinach, olive oil", "weight_loss")
        print("\n--- Recommendation Result ---")
        print(result)
    except Exception as e:
        print(f"Error testing recommender: {e}")