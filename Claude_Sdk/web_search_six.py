from anthropic import Anthropic
from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

# ── Web Search with Claude + Tavily ────────────────────────────────────────
# Claude does NOT have a built-in web search tool (unlike OpenAI's
# web_search_preview). We integrate Tavily as an external search provider.
#
# OpenAI approach: tools=[{"type": "web_search_preview"}]  — one API call does it all
# Claude approach: explicit two-step pipeline
#   Step 1 → Tavily fetches real-time web results
#   Step 2 → Claude reads those results and reasons over them
#
# This pattern is more transparent: you can inspect exactly what was searched
# and what sources Claude is reasoning from.
# ───────────────────────────────────────────────────────────────────────────

claude = Anthropic()
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

topic = "Find the latest news about Black holes and summarize it in simple terms."

# ── Step 1: Tavily searches the web ───────────────────────────────────────
print("Searching the web...")
search_results = tavily.search(query=topic, max_results=3)

# Format results for Claude's context window
sources_text = "\n\n".join([
    f"Source: {r['url']}\n{r['content']}"
    for r in search_results["results"]
])

print(f"Found {len(search_results['results'])} sources\n")

# ── Step 2: Claude explains in simple terms ───────────────────────────────
explanation_response = claude.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=400,
    system="Provide a clear, simple explanation suitable for high school students.",
    messages=[
        {
            "role": "user",
            "content": (
                f"Based on these web search results, summarize the latest news "
                f"about black holes:\n\n{sources_text}"
            )
        }
    ]
)

explanation = explanation_response.content[0].text  # .text needed — injected into next prompt string
print("Explanation:")
print(explanation_response.content[0].text)

# ── Step 3: Claude generates practice questions ───────────────────────────
quiz_response = claude.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=500,
    system="Create educational questions that test understanding of the explanation provided.",
    messages=[
        {
            "role": "user",
            "content": f"""Based on this explanation, create 3 practice questions with answers:

{explanation}

Generate:
1. One easy multiple-choice question
2. One medium fill-in-the-blank question
3. One challenging short-answer question

Include the correct answers at the end."""
        }
    ]
)

print("\nPractice Questions:")
print(quiz_response.content[0].text)

print("\n" + "=" * 60)
print("COMPLETE: Web Search (Tavily) → Explanation (Claude) → Quiz (Claude)")
print("=" * 60)
