import time
from typing import Dict, Any
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from agents import classify_page, extract_id_info, extract_discharge_info, extract_bill_info

class GraphState(TypedDict):
    claim_id: str
    pages: Dict[int, str]
    classifications: Dict[int, str]
    id_data: Dict[str, Any]
    discharge_data: Dict[str, Any]
    bill_data: Dict[str, Any]
    final_output: Dict[str, Any]

def segregator_node(state: GraphState) -> Dict:
    print("\n[Sorter]: Looking at the pages...")
    classifications = {}
    for page_num, text in state["pages"].items():
        if len(text.strip()) < 10:
            print(f"[Sorter]: Page {page_num} is basically blank. Skipping.")
            continue

        result = classify_page(text, page_num)
        clean_label = str(result.doc_type).lower().strip()
        classifications[page_num] = clean_label
        print(f"[Sorter]: I labeled Page {page_num} as -> '{clean_label}'")

    return {"classifications": classifications}

def id_agent_node(state: GraphState) -> Dict:
    print("\n[Expert 1 - ID]: Waiting in line for my turn...")
    time.sleep(2) # Wait 2 seconds

    relevant_pages = [state["pages"][p] for p, doc_type in state.get("classifications", {}).items()
                      if "identity" in doc_type or "claim" in doc_type]

    print(f"[Expert 1 - ID]: I grabbed {len(relevant_pages)} pages. Reading now!")
    if not relevant_pages:
        return {"id_data": {}}

    combined_text = "\n".join(relevant_pages)
    data = extract_id_info(combined_text)
    return {"id_data": data.model_dump() if data else {}}

def discharge_summary_node(state: GraphState) -> Dict:
    print("\n[Expert 2 - Discharge]: Waiting in line for my turn...")
    time.sleep(8) # Wait 8 seconds so Expert 1 can finish

    relevant_pages = [state["pages"][p] for p, doc_type in state.get("classifications", {}).items()
                      if "discharge" in doc_type]

    print(f"[Expert 2 - Discharge]: I grabbed {len(relevant_pages)} pages. Reading now!")
    if not relevant_pages:
        return {"discharge_data": {}}

    combined_text = "\n".join(relevant_pages)
    data = extract_discharge_info(combined_text)
    return {"discharge_data": data.model_dump() if data else {}}

def itemized_bill_node(state: GraphState) -> Dict:
    print("\n[Expert 3 - Bill]: Waiting in line for my turn...")
    time.sleep(14) # Wait 14 seconds so Expert 1 and 2 can finish

    relevant_pages = [state["pages"][p] for p, doc_type in state.get("classifications", {}).items()
                      if "bill" in doc_type or "receipt" in doc_type]

    print(f"[Expert 3 - Bill]: I grabbed {len(relevant_pages)} pages. Reading now!")
    if not relevant_pages:
        return {"bill_data": {}}

    combined_text = "\n".join(relevant_pages)
    data = extract_bill_info(combined_text)
    return {"bill_data": data.model_dump() if data else {}}

def aggregator_node(state: GraphState) -> Dict:
    print("\n[Glue Guy]: Putting the final report together!")
    final_output = {
        "claim_id": state.get("claim_id", "Unknown"),
        "patient_identity": state.get("id_data", {}),
        "discharge_summary": state.get("discharge_data", {}),
        "billing_details": state.get("bill_data", {})
    }
    return {"final_output": final_output}

workflow = StateGraph(GraphState)

workflow.add_node("segregator", segregator_node)
workflow.add_node("id_agent", id_agent_node)
workflow.add_node("discharge_summary_agent", discharge_summary_node)
workflow.add_node("itemized_bill_agent", itemized_bill_node)
workflow.add_node("aggregator", aggregator_node)

workflow.add_edge(START, "segregator")
workflow.add_edge("segregator", "id_agent")
workflow.add_edge("segregator", "discharge_summary_agent")
workflow.add_edge("segregator", "itemized_bill_agent")
workflow.add_edge("id_agent", "aggregator")
workflow.add_edge("discharge_summary_agent", "aggregator")
workflow.add_edge("itemized_bill_agent", "aggregator")
workflow.add_edge("aggregator", END)

app_graph = workflow.compile()