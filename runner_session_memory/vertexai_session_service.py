import asyncio
from google.adk.runners import Runner
from google.adk.sessions import VertexAiSessionService
from google.genai import types
from task_agent import task_agent
import os

os.environ["GOOGLE_API_KEY"] = "YOUR-KEY-HERE"

REASONING_ENGINE_APP_NAME = "projects/learn-adk-476816/locations/us-central1/reasoningEngines/1461290535732903936"
PROJECT_ID = "learn-adk-476816"
LOCATION = "us-central1"

session_service = VertexAiSessionService(project=PROJECT_ID, location=LOCATION)

initial_state = {
    "username": "User",
    "tasks": []
}

# Application and user identifiers
app_name = REASONING_ENGINE_APP_NAME
user_id = "example_user"
#session_id =  "main_task_session"


# Create a runner with our agent and session service
runner = Runner(
    app_name=app_name,
    agent=task_agent,
    session_service=session_service
)


async def main():
    session_id = "9179168645761204224"
    session = None
    try:
        session = await session_service.get_session(
            app_name=app_name,
            user_id=user_id,
            session_id=session_id
        )
    except Exception as e:
        # This catches any other unexpected Python errors
        print(f"An unexpected error occurred: {e}")
        print("Proceeding to create a new session.")


    if session is not None:
        print("Resuming existing session.")
    else:
        # If get_session returns None, create a new session
        session = await session_service.create_session(
            app_name=app_name,
            user_id=user_id,
            #session_id=session_id,
            state=initial_state
        )
        print("Creating new session.")
        session_id = session.id
        print("Session id:", session_id)
    # Now, 'session' is guaranteed to be a valid Session object
    print(f"Initial/Resumed state: {session.state}")

    # Interactive chat loop
    print("\nTask Agent Chat (Type 'exit'  to end)")
    print("--------------------------------------------------------")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit"]:
            print("Goodbye! Your tasks have been saved.")
            break

        # Create content from the user query
        content = types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )

        # Run the agent with the user query
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=content
        ):
            final_response = None
            if event.is_final_response() and event.content and event.content.parts:
                final_response = "".join(p.text for p in event.content.parts if p.text)

        # Get updated session to see state after processing
        session = await session_service.get_session(
            app_name=REASONING_ENGINE_APP_NAME,
            user_id=user_id,
            session_id=session_id
        )
        print(f"\nState after processing: {session.state}")

        print(f"\nAgent: {final_response}")

if __name__ == "__main__":
    asyncio.run(main())