from langchain_core.messages import HumanMessage 
from langgraph.graph import MessagesState , StateGraph , END

from node import run_agent_reasoning, tool_node

from dotenv import load_dotenv
import os 
load_dotenv(); 

from langfuse.langchain import CallbackHandler

langfuse_handler = CallbackHandler()


from langfuse import get_client

langfuse = get_client()

print("Auth status:", langfuse.auth_check())


AGENT_REASON ="agent_reason"
ACT = "act"
LAST = -1

flow = StateGraph(MessagesState)

def should_continue(state:MessagesState) -> str:
    if not state["messages"][LAST].tool_calls:
        return END
    return ACT


flow.add_node(AGENT_REASON, run_agent_reasoning)
flow.set_entry_point(AGENT_REASON)
flow.add_node(ACT, tool_node)


flow.add_conditional_edges(AGENT_REASON, should_continue , {
    END : END,
    ACT : ACT
})

flow.add_edge(ACT, AGENT_REASON)

app = flow.compile()
app.get_graph().draw_mermaid_png(output_file_path = "flow.png")


if __name__ == "__main__":
    print("LangGraph Main Function")

    response = app.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Tell me the weather in Delhi? List it and triple it"
                )
            ]
        },
        config={
            "callbacks": [langfuse_handler]
        }
    )
    print(response["messages"][LAST].content)

    get_client().flush()

 
