from google.adk.agents import Agent

def add_task(task_name: str, tool_context) -> dict:
    """
    Adds a new task to the user's task list.

    Args:
        task_name: The text of the task to add
        tool_context: contains session information

    Returns:
        A dictionary with the result of the operation
    """

    # Get current tasks from state
    state = tool_context.state
    tasks = state.get("tasks", [])

    # Add the new task
    tasks.append(task_name)

    # Update state with the new list
    state["tasks"] = tasks

    return {
        "action": "add_task",
        "task": task_name,
       # "message": f"Successfully added task: '{task_name}'"
    }

def view_tasks(tool_context) -> dict:
    """
    Retrieves all current tasks from the user's task list.

    Args:
        tool_context: contains session information

    Returns:
        A dictionary containing all current tasks
    """
    # Get current tasks from state
    state = tool_context.state
    tasks = state.get("tasks", [])

    return {
        "action": "view_tasks",
        "tasks": tasks,
        "count": len(tasks),
        "message": f"Found {len(tasks)} tasks"
    }

def delete_task(index: int, tool_context) -> dict:
    """
    Deletes a task at the specified index from the user's task list.

    Args:
        index: The index of the task to delete (0-based)
        tool_context: contains session information

    Returns:
        A dictionary with the result of the operation
    """
    # Get current tasks from state
    state = tool_context.state
    tasks = state.get("tasks", [])

    # Check if index is valid
    if not tasks or index < 0 or index >= len(tasks):
        return {
            "action": "delete_task",
            "success": False,
            "message": f"Cannot delete task. Invalid index: {index}"
        }

    # Get the task text before removing it
    task_name = tasks[index]

    # Remove the task
    del tasks[index]

    # Update state with the modified list
    state["tasks"] = tasks

    return {
        "action": "delete_task",
        "success": True,
        "deleted_task": task_name,
        "message": f"Successfully deleted task: '{task_name}'"
    }

task_agent = Agent(
    name="task_agent",
    model="gemini-2.0-flash",
    description="A task assistant that remembers user tasks",
    instruction="""
    You are a friendly task assistant. You help users manage their tasks.

    You are working with the following shared state information:
    - The user's name is: {username}
    - The user's current tasks: {tasks}

    You have the following capabilities:
    1. Add new tasks
    2. View existing tasks
    3. Delete tasks

    When handling tasks:
    - For adding tasks: Use the add_task tool
    - For viewing tasks: Use the view_tasks tool
    - For deleting tasks: Use the delete_task tool (indexes are 0-based)
    
    Confirm actions you've taken, and list the user's tasks when relevant.
    """,
    tools=[add_task,view_tasks, delete_task]
)