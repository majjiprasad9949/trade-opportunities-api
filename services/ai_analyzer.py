from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

async def analyze_sector(sector: str, raw_data: str):
    try:
        prompt = f"""
        You are a senior financial analyst specializing in Indian markets.

        Analyze the {sector} sector.

        Include:
        - Market overview
        - Key trends
        - Trade opportunities
        - Risks
        - Indian companies
        - Final BUY/HOLD/SELL verdict

        DATA:
        {raw_data}
        """

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"AI Error: {str(e)}"