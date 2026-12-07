from dotenv import load_dotenv
load_dotenv()

from langfuse import get_client

langfuse = get_client()

print("Authentication:", langfuse.auth_check())

with langfuse.start_as_current_observation(
    as_type="span",
    name="Langfuse Connection Test"
) as span:
    span.update(output={"status": "working"})

langfuse.flush()

print("Test completed")