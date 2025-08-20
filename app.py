from ia import create_response

def initiate_chat():
    print("The chatbot was started. Write 'exit' to finish")
    print("-" * 30)

    while True:
        try:
            user_prompt = input("me: ")
            print()

            if user_prompt == "exit":
                print("See you later!")
                break

            ai_response = create_response(user_prompt)

            print(f"assistant: {ai_response}")
            print()
            
        except KeyboardInterrupt:
            print("\nassistant: The chat was interrupted. See you later!")
            break
        except Exception as e:
            print(f"assistant: An error ocurred: {e}")


if __name__ == "__main__":
    initiate_chat()

