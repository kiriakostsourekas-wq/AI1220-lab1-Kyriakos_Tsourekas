# gpt.py
import json
from openai import OpenAI

client = OpenAI()

CATEGORIES = ["Meals", "Transport", "Lodging", "Office Supplies", 
"Entertainment", "Other"]

def normalize_amount(data):
    """Normalize the amount field to a float if possible.

    Args:
        data (dict): Model output containing an "amount" field.

    Returns:
        dict: The same dictionary with a normalized float "amount" value,
        or None when the value cannot be parsed.
    """
    amount = data.get("amount")
    if amount is None:
        return data
    if isinstance(amount, (int, float)):
        data["amount"] = float(amount)
        return data
    if isinstance(amount, str):
        cleaned = amount.strip().replace("$", "").replace(",", "")
        try:
            data["amount"] = float(cleaned)
        except ValueError:
            data["amount"] = None
    return data

def extract_receipt_info(image_b64):
    """Extract structured receipt fields from a base64-encoded image.

    Args:
        image_b64 (str): Base64-encoded receipt image bytes (JPEG/PNG).

    Returns:
        dict: Parsed JSON with keys: date, amount, vendor, category.

    Raises:
        json.JSONDecodeError: If the model response is not valid JSON.
        openai.OpenAIError: If the API request fails.

    Assumptions:
        The OpenAI client is configured via the OPENAI_API_KEY environment
        variable.
    """
    prompt = f"""
You are an information extraction system.
Extract ONLY the following fields from the receipt image:

date: the receipt date as a string
amount: the total amount paid as it appears on the receipt
vendor: the merchant or vendor name
category: one of [{", ".join(CATEGORIES)}]

Return EXACTLY one JSON object with these four keys and NOTHING ELSE.
Do not include explanations, comments, or formatting.
Do not wrap the JSON in markdown.
If a field cannot be determined, use null.

The output must be valid JSON.
"""
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        seed=43,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_b64}"
                        }
                    }
                ]
            }
        ]
    )
    data = json.loads(response.choices[0].message.content)
    return normalize_amount(data)
