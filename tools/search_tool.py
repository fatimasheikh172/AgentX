import requests

def web_search(query: str) -> str:
    """
    DuckDuckGo se web search karta hai — free, no API key needed.
    """
    try:
        url = "https://api.duckduckgo.com/"
        params = {
            "q": query,
            "format": "json",
            "no_html": "1",
            "skip_disambig": "1",
        }
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        results = []

        # Abstract (main answer)
        if data.get("Abstract"):
            results.append(f"📌 Summary: {data['Abstract']}")
            results.append(f"🔗 Source: {data.get('AbstractURL', '')}")

        # Related topics
        topics = data.get("RelatedTopics", [])[:4]
        for topic in topics:
            if isinstance(topic, dict) and topic.get("Text"):
                results.append(f"• {topic['Text']}")

        if not results:
            return f"🔍 '{query}' ke liye koi direct result nahi mila. Try a more specific query."

        return "\n".join(results)

    except Exception as ex:
        return f"❌ Search Error: {str(ex)}"