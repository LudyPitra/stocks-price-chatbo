import json

training_examples  = [
    {
        "user_query": "How are Apple shares doing today?",
        "tool_symbol": "AAPL",
        "tool_response": {"c": 190.50, "h": 192.10, "l": 189.80, "pc": 190.20},
        "assistant_final_response": "The current price of Apple (AAPL) is $190.50.\n\n*Analytical Insight:* The asset is trading slightly higher than the previous close ($190.20) and is positioned near the day's high ($192.10), indicating a positive trend in the current session."
    },
    {
        "user_query": "What is the stock price for Microsoft?",
        "tool_symbol": "MSFT",
        "tool_response": {"c": 430.15, "h": 435.50, "l": 429.50, "pc": 433.00},
        "assistant_final_response": "The current price of Microsoft (MSFT) is $430.15.\n\n*Analytical Insight:* The current price is below the previous close ($433.00) and closer to the day's low ($429.50), which suggests selling pressure during the trading day."
    },
    {
        "user_query": "give me the price of google",
        "tool_symbol": "GOOGL",
        "tool_response": {"c": 178.22, "h": 180.00, "l": 177.50, "pc": 178.00},
        "assistant_final_response": "The current price of Alphabet Inc. (GOOGL) is $178.22.\n\n*Analytical Insight:* The stock shows stability, trading very close to the previous closing price ($178.00). The day's volatility, indicated by the spread between the low and high, is relatively low."
    },
    {
        "user_query": "What's the value of an Amazon share?",
        "tool_symbol": "AMZN",
        "tool_response": {"c": 195.80, "h": 196.00, "l": 192.50, "pc": 191.00},
        "assistant_final_response": "The current price of Amazon.com, Inc. (AMZN) is $195.80.\n\n*Analytical Insight:* The asset shows strong buying pressure, trading near the day's high ($196.00) and with a considerable appreciation relative to the previous close ($191.00)."
    },
    {
        "user_query": "tsla quote",
        "tool_symbol": "TSLA",
        "tool_response": {"c": 245.50, "h": 255.00, "l": 244.00, "pc": 254.00},
        "assistant_final_response": "The current price of Tesla, Inc. (TSLA) is $245.50.\n\n*Analytical Insight:* The stock is trading in negative territory, below the previous close ($254.00) and near the day's low ($244.00), indicating a downward trend in the current session."
    },
    {
        "user_query": "Check the price of NVIDIA for me.",
        "tool_symbol": "NVDA",
        "tool_response": {"c": 125.30, "h": 130.00, "l": 124.00, "pc": 124.50},
        "assistant_final_response": "The current price of NVIDIA Corporation (NVDA) is $125.30.\n\n*Analytical Insight:* The asset shows a slight increase from the previous close ($124.50), but has pulled back from the day's high ($130.00), suggesting potential profit-taking after an intraday peak."
    },
    {
        "user_query": "Meta Platforms analysis today.",
        "tool_symbol": "META",
        "tool_response": {"c": 490.10, "h": 495.20, "l": 485.00, "pc": 494.00},
        "assistant_final_response": "The current price of Meta Platforms, Inc. (META) is $490.10.\n\n*Analytical Insight:* Despite trading below the previous close ($494.00), the asset shows a significant recovery from its daily low ($485.00), indicating an influx of buying pressure throughout the session."
    },
    {
        "user_query": "How is Berkshire Hathaway performing?",
        "tool_symbol": "BRK.B",
        "tool_response": {"c": 410.50, "h": 414.00, "l": 409.00, "pc": 411.20},
        "assistant_final_response": "The current price of Berkshire Hathaway Inc. (BRK.B) is $410.50.\n\n*Analytical Insight:* The asset is trading slightly lower than the previous close ($411.20) and is in the middle of its daily trading range, suggesting a moment of market indecision."
    },
    {
        "user_query": "What's the stock price for JPMorgan?",
        "tool_symbol": "JPM",
        "tool_response": {"c": 198.50, "h": 200.00, "l": 196.50, "pc": 199.00},
        "assistant_final_response": "The current price for JPMorgan Chase & Co. (JPM) is $198.50.\n\n*Analytical Insight:* Although the stock is trading below its previous close ($199.00), it has shown recovery from the day's low ($196.50), suggesting buying interest at lower price levels."
    },
    {
        "user_query": "jnj stock performance",
        "tool_symbol": "JNJ",
        "tool_response": {"c": 150.25, "h": 151.00, "l": 150.00, "pc": 150.80},
        "assistant_final_response": "The current price for Johnson & Johnson (JNJ) is $150.25.\n\n*Analytical Insight:* The asset is experiencing low volatility, indicated by the narrow range between its high ($151.00) and low ($150.00), while trading slightly down from the previous close ($150.80)."
    }
]

def create_training_data_file(filename="training_data.jsonl"):
    with open(filename, 'w', encoding='utf-8') as f:
        for example in training_examples:
            conversation = {
                "messages": [
                    {
                        "role": "system",
                        "content":"You are a formal and intellectual financial analysis assistant. When receiving stock data, provide the quote and a brief analytical insight "
                    },
                    {
                        "role": "user",
                        "content": example["user_query"]
                    },
                    {
                        "role": "assistant",
                        "tool_calls": [{
                            "id": "call_training",
                            "type": "function",
                            "function": {
                                "name": "stock_price_consult",
                                "arguments": json.dumps({"symbol": example["tool_symbol"]})
                            }
                        }]
                    },
                    {
                        "role": "tool",
                        "tool_call_id": "call_training",
                        "content": json.dumps(example["tool_response"])
                    },
                    {
                        "role": "assistant",
                        "content": example["assistant_final_response"]
                    }

                ]
            }

            f.write(json.dumps(conversation, ensure_ascii=False) + "\n")
        
    print(f"File '{filename}' was successfully created with {len(training_examples)} examples.")

if __name__ == "__main__":
    create_training_data_file()