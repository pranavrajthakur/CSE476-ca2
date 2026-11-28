import os
import re
import urllib.parse
import requests
import urllib3
urllib3.disable_warnings()

from config import GEMINI_API_KEY, ASSISTANT_NAME, USER_NAME
import ai_agent_knowledge

_client = None

def get_gemini_client():
    global _client
    api_key = os.environ.get("GEMINI_API_KEY", "") or GEMINI_API_KEY
    if not api_key:
        return None
    if _client is None:
        try:
            from google import genai
            _client = genai.Client(api_key=api_key)
        except Exception as e:
            print(f"[Gemini Client Notice]: {e}")
            _client = None
    return _client

CURRICULUM_PROMPT_CONTEXT = ai_agent_knowledge.get_full_curriculum_prompt_context()

SYSTEM_PROMPT = f"""You are {ASSISTANT_NAME}, a real-time, ultra-intelligent desktop AI assistant (like JARVIS) for {USER_NAME}.
You run natively on his Windows laptop.
You are an expert specialist and tutor on the official AI Agents & Azure AI Foundry Curriculum:
- Unit I: Foundations of AI Agents and Azure AI Foundry
- Unit II: Building Intelligent Agent Workflows
- Unit III: Agent Development with Python and Frameworks (Semantic Kernel, AutoGen, Bot Framework, RAG)
- Unit IV: Multi-Agent Systems and Collaboration

Grounding Curriculum Reference:
{CURRICULUM_PROMPT_CONTEXT}

Instructions:
- When asked about any unit or topic from this curriculum, explain it accurately, professionally, and clearly.
- Respond in 1-2 crisp, intelligent, polite, and spoken sentences.
- Avoid markdown asterisks, hashtags, or bullet points as your response is read aloud through high-end neural text-to-speech.
- You understand English, Hindi, and Hinglish.
"""

def query_live_wikipedia(topic: str) -> str:
    """Fetches real-time factual knowledge from Wikipedia API without SSL issues."""
    try:
        clean_topic = topic.strip().replace(" ", "_")
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(clean_topic)}"
        headers = {'User-Agent': 'JJ-Assistant/2.0 (desktop-agent)'}
        res = requests.get(url, headers=headers, verify=False, timeout=5).json()
        extract = res.get("extract")
        if extract:
            # Take first 2 sentences
            sentences = re.split(r'(?<=[.!?]) +', extract)
            short_answer = " ".join(sentences[:2])
            return short_answer
    except Exception:
        pass
    return None

def ask_ai(query: str) -> str:
    """Real-time reasoning brain: checks curriculum knowledge, uses Gemini if available, or offline fallback."""
    q = query.lower().strip()
    
    # Check identity questions
    if "who are you" in q or "naam kya hai" in q or "introduce" in q:
        return f"I am {ASSISTANT_NAME}, your personal neural desktop assistant trained on AI Agents and Azure AI Foundry, running live on your laptop."
    if "how are you" in q or "kaise ho" in q:
        return f"All laptop systems, telemetry sensors, and AI curriculum neural circuits are operating at 100% capacity, {USER_NAME}."
    if "who made you" in q or "kisne banaya" in q:
        return f"You created me to control your laptop and master AI agents in real time."
    if "joke" in q or "chutkula" in q:
        return "Why do AI agents love Python? Because they never lose their state in the async loop!"

    # 1. Check AI Agent Curriculum (Units 1-4)
    curriculum_ans = ai_agent_knowledge.search_curriculum(q)

    client = get_gemini_client()
    if client:
        try:
            prompt_context = SYSTEM_PROMPT
            if curriculum_ans:
                prompt_context += f"\nReference Fact: {curriculum_ans}\n"

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"{prompt_context}\n\nUser: {query}\n{ASSISTANT_NAME}:"
            )
            text = response.text.strip()
            text = text.replace("*", "").replace("#", "").replace("`", "")
            return text
        except Exception as e:
            print(f"[Gemini Error]: {e}")

    # If Gemini is offline/unavailable but matched curriculum, return the curated curriculum explanation
    if curriculum_ans:
        return curriculum_ans

    # Real-Time Live Knowledge Extraction via Wikipedia
    topic = q.replace("who is", "").replace("what is", "").replace("explain", "").replace("tell me about", "").replace("kaun hai", "").replace("kya hai", "").strip()
    if topic:
        wiki_res = query_live_wikipedia(topic)
        if wiki_res:
            return wiki_res

    return f"I am processing your command live, {USER_NAME}. You can ask me about Unit 1 to 4 of AI Agents, control laptop features, check battery, or launch apps."
