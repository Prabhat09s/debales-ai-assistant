from langgraph.graph import StateGraph
from typing import TypedDict
from transformers import pipeline

from rag import retrieve
from tools import serp_tool


# ✅ MODEL
llm = pipeline("text-generation", model="gpt2")


# ✅ LLM CALL (CLEAN OUTPUT)
def llm_call(prompt):
    result = llm(
        prompt,
        max_new_tokens=120,
        truncation=True,
        temperature=0.7,
        do_sample=True
    )

    output = result[0]["generated_text"]

    # ✅ remove prompt from output (VERY IMPORTANT)
    return output.replace(prompt, "").strip()


# ✅ STATE
class State(TypedDict):
    query: str
    route: str
    rag_data: str
    serp_data: str
    answer: str
    db: object


# ✅ ROUTER (IMPROVED)
def router_node(state):
    query = state["query"].lower()

    # ✅ fast keyword routing (better than LLM for this)
    if "debales" in query:
        route = "debales"
    elif any(word in query for word in ["what", "who", "when", "ai", "technology"]):
        route = "general"
    else:
        route = "mixed"

    return {"route": route}


# ✅ RAG
def rag_node(state):
    data = retrieve(state["db"], state["query"])
    return {"rag_data": data}


# ✅ SERP
def serp_node(state):
    data = serp_tool(state["query"])
    return {"serp_data": data}


# ✅ FINAL (CLEAN + CONTROLLED)
def final_node(state):
    context = ""

    if state["route"] in ["debales", "mixed"]:
        context += state.get("rag_data", "")

    if state["route"] in ["general", "mixed"]:
        context += "\n" + state.get("serp_data", "")

    # ✅ limit context to avoid token error
    context = context[:800]

    if context.strip() == "":
        return {"answer": "I don't know"}

    prompt = f"""
Answer in 1-2 lines only.

Use ONLY the context below.
If answer is not present, say "I don't know".

Context:
{context}

Question:
{state['query']}

Answer:
"""

    answer = llm_call(prompt)

    return {"answer": answer}


# ✅ BUILD GRAPH
def build_graph(db):
    graph = StateGraph(State)

    graph.add_node("router", router_node)
    graph.add_node("rag", rag_node)
    graph.add_node("serp", serp_node)
    graph.add_node("final", final_node)

    graph.set_entry_point("router")

    def route_logic(state):
        return state["route"]

    graph.add_conditional_edges("router", route_logic, {
        "debales": "rag",
        "general": "serp",
        "mixed": "rag"
    })

    graph.add_edge("rag", "serp")
    graph.add_edge("rag", "final")
    graph.add_edge("serp", "final")

    graph.set_finish_point("final")

    return graph.compile()