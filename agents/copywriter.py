import sys
from pathlib import Path
from typing import List
from pydantic import BaseModel, Field

# Add project root to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from agents.curator import CuratedTopic, CuratorAgent
from agents.scout import ScoutAgent
from services.llm import llm_service


class LinkedInDraft(BaseModel):
    """Represents a formatted, high-engagement LinkedIn post draft."""
    hook: str = Field(description="Attention-grabbing first 1-2 lines before the '...see more' button.")
    key_takeaways: List[str] = Field(description="3-4 bullet points breaking down the story concisely.")
    discussion_question: str = Field(description="A provocative, conversational question to invite comments.")
    hashtags: List[str] = Field(description="3-5 relevant, non-spammy hashtags.")
    full_post: str = Field(description="The complete, copy-paste ready LinkedIn post.")


class CopywriterAgent:
    """Agent responsible for crafting engaging LinkedIn posts from curated topics."""

    SYSTEM_INSTRUCTION = """
    You are an elite Tech Essayist and Thought Leader on LinkedIn (writing in the voice of a seasoned engineer and founder).
    Your goal is to write a short, punchy, scroll-stopping LinkedIn post about a curated tech story.
    
    CRITICAL CONSTRAINTS (STRICT):
    1. STRICT WORD LIMIT: Total post MUST be under 120-140 words. Absolutely NO long essays or walls of text.
    2. STRICTLY FORBIDDEN: DO NOT start with "Imagine" or variations of "Imagine this".
    3. NO REPETITIVE ROBOTIC BULLETS: Avoid mechanical templates like identical "Emoji + The [Noun]:" on every line. Vary the phrasing naturally.
    4. NO CORPORATE FLUFF: Ban words like 'game-changer', 'testament to', 'delve', 'pivotal', 'revolutionize', 'landscape'. Speak plainly, engineer-to-engineer.
    
    POST STRUCTURE (Keep it tight and fast to read in under 20 seconds):
    
    1. THE HOOK (1-2 lines maximum):
       A bold, provocative opening statement that challenges mainstream assumptions or highlights an unseen reality.
    
    2. THE CONTEXT (1 crisp sentence):
       What actually happened in plain English. No long history lessons.
    
    3. THE CORE TAKEAWAYS (Exactly 3 bullets, STRICTLY 1 SHORT LINE EACH):
       - Use clean visual anchors (⚡, 💡, 📌, 🔍) and occasional Unicode bolding (e.g. 𝗧𝗵𝗲 𝗦𝗵𝗶𝗳𝘁:).
       - Each bullet must be a single, high-density observation (under 15 words per bullet).
    
    4. THE DISCUSSION QUESTION (1 sentence):
       A sharp, provocative question about real-world engineering or leadership trade-offs that prompts senior tech professionals to comment.
    
    5. CITATION & HASHTAGS:
       - Source link on its own line.
       - 3 targeted hashtags (e.g. #SoftwareEngineering #AI #TechLeadership).
    """

    def __init__(self, llm=llm_service):
        self.llm = llm

    def draft_post(self, topic: CuratedTopic) -> LinkedInDraft:
        """Converts a CuratedTopic into a finished LinkedIn post draft."""
        prompt = f"""
        Write a concise, high-impact LinkedIn post (STRICTLY under 130 words) based on this story:
        
        Headline: {topic.selected_title}
        Source: {topic.selected_source}
        Link: {topic.selected_link}
        Context & Why it matters: {topic.why_it_matters}
        Angle to explore: {topic.hook_angle}
        
        Rules:
        - Keep total word count under 130 words.
        - Exactly 3 bullets, max 1 short line each.
        - Zero filler or generic fluff.
        - Format with clean line breaks so it reads fast on mobile.
        """

        draft = self.llm.generate_structured(
            prompt=prompt,
            response_schema=LinkedInDraft,
            system_instruction=self.SYSTEM_INSTRUCTION,
        )

        # Sanitize literal escaped newlines if returned by the LLM
        if "\\n" in draft.full_post:
            draft.full_post = draft.full_post.replace("\\r\\n", "\n").replace("\\n", "\n")

        return draft


if __name__ == "__main__":
    print("--- Testing Full Agent Pipeline (Scout -> Curator -> Copywriter) ---")
    
    print("1. Scout is fetching news...")
    scout = ScoutAgent()
    articles = scout.fetch_articles(limit_per_feed=2)
    
    print("\n2. Curator is picking the top story...")
    curator = CuratorAgent()
    topic = curator.curate(articles)
    print(f"   Selected: {topic.selected_title} ({topic.virality_score}/100)")
    
    print("\n3. Copywriter is drafting the LinkedIn post...")
    copywriter = CopywriterAgent()
    draft = copywriter.draft_post(topic)
    
    print("\n" + "="*50)
    print("📄 READY-TO-POST LINKEDIN DRAFT:")
    print("="*50)
    print(draft.full_post)
    print("="*50)
