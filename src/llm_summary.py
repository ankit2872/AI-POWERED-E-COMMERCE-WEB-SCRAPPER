import requests
import logging
from config import OPENROUTER_API_KEY

logger = logging.getLogger(__name__)

def generate_summary(results, alerts):
    if not OPENROUTER_API_KEY:
        logger.warning("No OpenRouter API key found. Skipping summary.")
        return None

    products_text = "\n".join([
        f"- {r['title']}: £{r['price']}, Rating {r['rating']}/5, {r['availability']}"
        for r in results if r["price"] is not None
    ])

    alerts_text = ""
    if alerts:
        alerts_text = "\nPrice drops detected:\n" + "\n".join([
            f"- {a['title']}: £{a['old_price']} → £{a['new_price']} (↓{a['drop_pct']}%)"
            for a in alerts
        ])
    else:
        alerts_text = "\nNo price drops detected in this run."

    prompt = f"""You are a price intelligence analyst. Analyze this product data and write a short 3-4 sentence summary covering: overall price range, which product offers best value based on price and rating, and any notable trends.

Product data:
{products_text}
{alerts_text}

Write a clear, concise analyst summary:"""

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "nvidia/nemotron-3-super-120b-a12b:free",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 200,
            },
            timeout=30,
        )
        data = response.json()

        summary = data["choices"][0]["message"]["content"].strip()
        logger.info("LLM summary generated.")
        return summary

    except Exception as e:
        logger.error(f"LLM summary failed: {e}")
        print("Full API response:", data)
        return None
