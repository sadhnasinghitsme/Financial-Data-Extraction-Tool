import json
import re
import os
import pandas as pd
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def extract_financial_data(text):
    prompt = get_prompt_financial() + text

    client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": prompt}]
    )

    content = response.choices[0].message.content

    # Strip markdown code fences if present
    content = re.sub(r"```(?:json)?\s*", "", content).strip()

    try:
        data = json.loads(content)
        return pd.DataFrame(data.items(), columns=["Measure", "Value"])
    except (json.JSONDecodeError, IndexError):
        # Try extracting just the JSON object
        match = re.search(r"\{.*\}", content, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group())
                return pd.DataFrame(data.items(), columns=["Measure", "Value"])
            except json.JSONDecodeError:
                pass

    return pd.DataFrame({
        "Measure": ["Company Name", "Stock Symbol", "Revenue", "Net Income", "EPS"],
        "Value": ["", "", "", "", ""]
    })


def get_prompt_financial():
    return """
Please retrieve company name, revenue, net income, and earnings per share (EPS)
from the following news article. If you can't find the information return "".
Do not make things up.

Always return a valid JSON like:

{
"Company Name": "Walmart",
"Stock Symbol": "WMT",
"Revenue": "12.34 million",
"Net Income": "34.78 million",
"EPS": "2.1 $"
}

News Article:
------------------------
"""


if __name__ == "__main__":
    text = """
Tesla's earnings this quarter blew all estimates.
Tesla reported revenue of $96 billion and net income of $15 billion with EPS of $3.5.
"""

    df = extract_financial_data(text)
    print(df)