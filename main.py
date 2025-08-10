 # console_support_agent
from dotenv import load_dotenv
import openai
import os
import app
# API key set karo
load_dotenv()
GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")

# Assistant create 
def create_assistant():
    assistant = openai.beta.assistants.create(
        name="Support Agent",
        instructions="You are a helpful support agent. Answer user questions clearly.",
        model="gpt-4o"
    )
    return assistant.id

# (user ke messages)
def create_thread():
    thread = openai.beta.threads.create()
    return thread.id

# Message bhejna aur response lena
def send_message_and_get_response(assistant_id, thread_id, user_input):
    openai.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=user_input
    )

    run = openai.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=assistant_id
    )

    # Wait until complete
    while True:
        run_status = openai.beta.threads.runs.retrieve(
            thread_id=thread_id,
            run_id=run.id
        )
        if run_status.status == "completed":
            break

    # Get messages
    messages = openai.beta.threads.messages.list(thread_id=thread_id)
    response = messages.data[0].content[0].text.value
    return response

# Main program
def main():
    assistant_id = create_assistant()
    thread_id = create_thread()

    print("Support Agent ready. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        response = send_message_and_get_response(assistant_id, thread_id, user_input)
        print("Agent:", response)
        print()

if __name__ == "__main__":
    main()

 
 