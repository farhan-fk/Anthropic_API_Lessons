# ── Project Exercise: Multi-Step Web Search with Claude + Tavily ───────────
#
# This file is a guided exercise. Implement the two scenarios below using
# the pattern from web_search_six.py (Tavily → Claude → Claude).
#
# TOOLS NEEDED:
#   from anthropic import Anthropic
#   from tavily import TavilyClient
#
# REMINDER — Claude + Tavily pattern:
#   tavily.search(query=..., max_results=3)   ← real-time web data
#   claude.messages.create(...)               ← reasoning over that data
# ──────────────────────────────────────────────────────────────────────────

# ── Exercise 1: Healthcare Claims Denial Trends ────────────────────────────
#
# Claude Call 1 (with Tavily web search):
#   query = "AI automation healthcare claims denial management best practices 2025"
#   Ask Claude: "Based on these search results, summarise the latest trends
#               in AI-powered claims denial reduction for health insurers."
#
# Claude Call 2 (analysis — no web search needed, use Call 1 output):
#   Prompt: "Based on this industry data: {call_1_output}
#            Create an action plan for an EXL healthcare analytics engagement:
#            1. Top root causes of high denial rates to investigate
#            2. AI/analytics interventions with the highest ROI
#            3. Recommended quick wins for the first 90 days"


# ── Exercise 2: AI in Insurance Underwriting Report ───────────────────────
#
# Claude Call 1 (with Tavily web search):
#   query = "AI machine learning insurance underwriting automation trends 2025"
#   Ask Claude: "Summarise the latest developments in AI-driven insurance
#               underwriting and what insurers are adopting."
#
# Claude Call 2 (internal report — no web search):
#   Prompt: "Using this industry intelligence: {call_1_output}
#            Create a monthly insights update for EXL's insurance analytics clients:
#            1. Key industry trends and what they mean for underwriters
#            2. Where EXL's analytics capabilities add the most value
#            3. Emerging opportunities EXL should position for
#            4. Discussion questions for client strategy meetings"
