import httpx

async def fetch_sector_news(sector: str):
    query = f"{sector} India market trends news"

    url = f"https://api.duckduckgo.com/?q={query}&format=json"

    async with httpx.AsyncClient() as client:
        try:
            res = await client.get(url)
            data = res.json()

            topics = data.get("RelatedTopics", [])
            text_data = []

            for t in topics[:5]:
                if "Text" in t:
                    text_data.append(t["Text"])

            return "\n".join(text_data) or "Limited data available"

        except Exception:
            return "Data fetch failed"