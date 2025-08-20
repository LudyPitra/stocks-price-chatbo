import re
import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from functions import stock_price_consult


load_dotenv()
token = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=token)

tools = [
    {
        "type": "function",
        "function": {
            "name" : "stock_price_consult",
            "description": "Consult the stock price of a company using its stock symbol. Returns a dict with the current price ('c'), high ('h'), low('l'), and volume of the stock.",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {
                        "type": "string",
                        "description": "The stock symbol or ticker of the company (e.g., AAPL for Apple Inc., GOOGL for Alphabet Inc.). And could be the name of the company (e.g., Apple, Alphabet)."
                    }
                },
                "required": ["symbol"]
            }
        }
    }
]

def clean_response(content):
    """
    Limpa e normaliza a resposta da API para evitar problemas de formatação.
    Remove caracteres de controle, normaliza espaços e garante encoding.
    """

    if not content:
        return "Error: Content empty"
    
    if isinstance(content, bytes):
        content = content.decode("utf-8", errors="ignore")

    content=str(content)

    content = ''.join(char for char in content if ord(char) >= 32 or char in '\n\r\t')

    content = re.sub(r'[ \t]+', ' ', content)
    content = re.sub(r'\n\s*\n', '\n\n', content) 
    content = content.strip()
    return content

def create_response(user_query):
    messages = [ 
        {"role": "user", "content": user_query}
        ]

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo-0125",
            messages=messages,
            tools=tools,
            tool_choice="auto",
        )

        message = response.choices[0].message

        if message.tool_calls:
            call = message.tool_calls[0]
            function_name = call.function.name
            arguments = json.loads(call.function.arguments)

            if function_name == "stock_price_consult":
                result = stock_price_consult(**arguments)

                messages.append({
                    "role": "assistant",
                    "name": message.content,
                    "tool_calls": message.tool_calls
                })

                messages.append({
                    "role":"tool",
                    "tool_call_id": call.id,
                    "content":json.dumps(result)
                })

                second_response = client.chat.completions.create(
                    model="gpt-3.5-turbo-0125",
                    messages=messages,
                    tools=tools,
                    tool_choice="auto",
                )

                content = second_response.choices[0].message.content
                return clean_response(content)
            
        content = response.choices[0].message.content
        return clean_response(content)
    except Exception as e:
        return f"{str(e)}"
    