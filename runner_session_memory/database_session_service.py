import asyncio
from google.adk.runners import Runner
from google.adk.sessions import DatabaseSessionService
from google.genai import types
from task_agent import task_agent
import os


os.environ["GOOGLE_API_KEY"] = "<your-key>"


session_service = DatabaseSessionService(
    db_url="sqlite:///./adk_sessions.db"
)

initial_state = {
    "username": "User",
    "tasks": []
}

# Application and user identifiers
app_name = "task_app"
user_id = "example_user"
session_id =  "main_task_session"


# Create a runner with our agent and session service
runner = Runner(
    app_name="task_app",
    agent=task_agent,
    session_service=session_service
)

async def main():
    session = await session_service.get_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id
    )

    if session is not None:
        print("Resuming existing session.")
    else:
        # If get_session returns None, create a new session
        session = await session_service.create_session(
            app_name=app_name,
            user_id=user_id,
            session_id=session_id,
            state=initial_state
        )
        print("Creating new session.")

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
            app_name="task_app",
            user_id=user_id,
            session_id=session_id
        )
        print(f"\nState after processing: {session.state}")

        print(f"\nAgent: {final_response}")

if __name__ == "__main__":
    asyncio.run(main())