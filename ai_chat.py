"""Groq-powered AI chat for locality investment questions."""

import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_MODEL = "llama-3.1-8b-instant"


def _build_system_prompt(df):
    """Builds the system prompt with scoring context and a data summary."""
    top5 = df.nsmallest(5, "Rank")[["Locality", "Rank", "Score"]]
    top5_lines = ", ".join(
        f"{r.Locality} (#{int(r.Rank)}, {r.Score})" for r in top5.itertuples()
    )
    price_min = int(df["Price_Per_Sqft"].min())
    price_max = int(df["Price_Per_Sqft"].max())
    tier_counts = df["Tier"].value_counts().to_dict()
    tier_summary = ", ".join(f"{k}: {v}" for k, v in tier_counts.items())

    return (
        "You are a real estate data analyst assistant. You have access to a "
        "scored dataset of 20 Bhubaneswar residential localities. The top "
        "opportunities are Tamando (#1, 78.3), Jatni (#2, 77.6), Damana (#3, 76.3). "
        "The scoring uses 6 parameters: Price Appreciation (25%), Affordability (20%), "
        "Infrastructure (20%), Current Price (15%), Demand Growth (10%), "
        "Future Development (10%). Answer concisely and refer to the data.\n\n"
        f"Data summary — Top 5 by score: {top5_lines}. "
        f"Price range: ₹{price_min:,}–₹{price_max:,}/sqft. "
        f"Tier distribution: {tier_summary}."
    )


def get_ai_response(user_question, df):
    """Returns an AI-generated answer about the locality dataset."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return (
            "AI chat is not configured. Please add your free Groq API key "
            "to the .env file."
        )

    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            max_tokens=400,
            messages=[
                {"role": "system", "content": _build_system_prompt(df)},
                {"role": "user", "content": user_question},
            ],
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        return f"Sorry, the AI service returned an error: {exc}"
