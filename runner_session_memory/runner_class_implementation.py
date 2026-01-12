import asyncio
import os
from google.adk.agents import LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

os.environ["GOOGLE_API_KEY"] = "<YOUR-API-KEY>"

# --- 2. Define your Agent ---
math_agent = LlmAgent(
    name="math_agent",
    model="gemini-2.5-flash",  # Specify the model you want to use
    instruction=(
        "You are a helpful math assistant. "
        "Your only task is to solve math problems and provide the answer. "
        "If the question is not about math, politely decline."
    ),
    description="An agent that solves math problems."
)


# The SessionService stores the conversation history.
session_service = InMemorySessionService()

# The Runner orchestrates the interaction between the user, agent, and session.
runner = Runner(
    agent=math_agent,
    app_name="math_app",
    session_service=session_service
)


APP_NAME = "math_app"
USER_ID = "main_user"
SESSION_ID = "session_123"


async def main():

    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID
    )

    while True:
        # Get input from the user
        user_query = input("You: ")
        if user_query.lower() == 'exit':
            print("Goodbye!")
            break

        # Create the user's message in the format ADK expects
        user_message = types.Content(
            role="user",
            parts=[types.Part(text=user_query)]
        )

        print("Agent is thinking...")
        final_response = ""

        async for event in runner.run_async(
                user_id=USER_ID,
                session_id=SESSION_ID,
                new_message=user_message
        ):
            if event.is_final_response() and event.content and event.content.parts:
                final_response = "".join(p.text for p in event.content.parts if p.text)

        print(f"Agent: {final_response}"
        )


# Run the asynchronous main function
if __name__ == "__main__":
    asyncio.run(main())