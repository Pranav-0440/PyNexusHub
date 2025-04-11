from gpt4all import GPT4All

# Load the model (GPT4All or Mistral)
model = GPT4All("mistral-7b-instruct-v0.1.Q4_0.gguf", model_path="models") # Ensure the file is in the models/ folder

def chat_with_ai():
    print("🔒 PGX Offline Assistant [Type 'exit' to quit]\n")
    with model.chat_session():
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit"]:
                break

            response = model.generate(user_input, max_tokens=200)
            print("PGX AI:", response)

if __name__ == "__main__":
    chat_with_ai()

