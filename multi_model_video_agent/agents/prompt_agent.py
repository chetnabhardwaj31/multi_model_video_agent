from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_google_genai.chat_models import ChatGoogleGenerativeAIError

def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        temperature=0.4
    )

async def optimize_prompt(user_prompt: str) -> str:
    try:
        llm = get_llm()
        response = await llm.ainvoke(
            f"Enhance this prompt for cinematic video generation:\n{user_prompt}"
        )
        return response.content
    except Exception as e:
        # 🔥 fallback so pipeline never breaks
        return f"Cinematic, high quality, dramatic lighting: {user_prompt}"
