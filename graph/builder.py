from typing import TypedDict, List, Literal, Annotated
from core.llm import fast_llm, powerful_llm, qwen_llm
from core.privacy import privacy_guard
from core.rag import rag_engine
from core.mcp_server import (
    get_weather, 
    find_hidden_gems, 
    check_visa_requirements,
    get_local_time,
    currency_converter
)
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.tools import Tool
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langgraph.graph.message import add_messages

# Initialize Travel RAG
rag_engine.index_docs([
    "Paris is known as the City of Light and has the Eiffel Tower.",
    "Tokyo has amazing sushi and the Shibuya Crossing.",
    "New York's Central Park is a must-visit for nature lovers.",
    "Travel tip: Always carry a portable charger.",
    "Travel tip: Learn basic phrases in the local language.",
    "Safety: Keep digital copies of your passport.",
    "Budget: Street food is often safe and delicious in Southeast Asia."
])

# Use the decorated tools directly
travel_tools = [
    get_weather,
    find_hidden_gems,
    check_visa_requirements,
    get_local_time,
    currency_converter
]

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]
    destination: str
    duration: int
    interests: List[str]
    itinerary: str
    feedback: str
    iterations: int

def planner_node(state: AgentState):
    # Privacy Guard
    safe_destination = privacy_guard.mask_data(state['destination'])
    
    # RAG lookup
    rag_context = rag_engine.query(safe_destination)
    
    # Router Pattern
    trip_is_complex = state['duration'] > 5 or len(state['interests']) > 3
    
    # Select LLM based on complexity; both support tool calling via Groq
    base_llm = qwen_llm if trip_is_complex else fast_llm
    selected_llm = base_llm.bind_tools(travel_tools)
    
    system_msg = SystemMessage(content=f"""You are a Travel Planner expert.
    Context from Knowledge Base: {rag_context}
    
    INSTRUCTIONS:
    1. If you need weather, visa, or currency information, YOU MUST use the provided tools.
    2. Do NOT ask the user for more information like citizenship or dates; assume defaults or use tools if possible.
    3. If you have enough information, respond ONLY with the final itinerary for a {state['duration']} day trip to {safe_destination} focusing on {state['interests']}.
    4. If you call a tool, do not provide an itinerary until you receive the tool output.""")
    
    # Prepend feedback if exists
    current_messages = list(state['messages'])
    if state.get("feedback"):
        current_messages.append(HumanMessage(content=f"Previous feedback to fix: {state['feedback']}"))
    
    # Ensure there is at least one HumanMessage for models requiring a user query
    if not any(isinstance(m, HumanMessage) for m in current_messages):
        current_messages.append(HumanMessage(content=f"Please plan my trip to {safe_destination}."))
    
    response = selected_llm.invoke([system_msg] + current_messages)
    
    # Update itinerary only if there is content (avoiding empty tool-call responses)
    new_itinerary = response.content if response.content else state.get("itinerary", "")
    
    return {
        "messages": [response], 
        "itinerary": new_itinerary, 
        "iterations": state.get("iterations", 0) + 1
    }

def validator_node(state: AgentState):
    # Validations use the powerful model
    safe_destination = privacy_guard.mask_data(state['destination'])
    prompt = f"Critically evaluate this itinerary for {safe_destination}: {state['itinerary']}. Does it meet all interests: {state['interests']}? If it's perfect, reply 'VALID'. If not, provide specific feedback starting with 'FIX:'."
    
    response = powerful_llm.invoke(prompt)
    content = response.content # ChatGroq returns an AIMessage, use .content
    
    if "VALID" in content or state.get("iterations", 0) >= 3:
        return {"feedback": "", "itinerary": state["itinerary"]}
    return {"feedback": content}

def should_continue(state: AgentState):
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return "validator"

def route_next(state: AgentState) -> Literal["planner", "__end__"]:
    if state["feedback"]:
        return "planner"
    return END

def get_travel_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("planner", planner_node)
    workflow.add_node("validator", validator_node)
    workflow.add_node("tools", ToolNode(travel_tools))
    
    workflow.set_entry_point("planner")
    workflow.add_conditional_edges("planner", should_continue)
    workflow.add_edge("tools", "planner")
    workflow.add_conditional_edges("validator", route_next)
    
    return workflow.compile()
