
import os
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from agents import AgentState, planner_agent, researcher_agent, writer_agent, reviewer_agent

load_dotenv()

def router(state: AgentState):
    if state["review_feedback"] == "APPROVED":
        return END
    if state.get("revision_count", 0) >= 3:
        print("达到最大修改次数，强制通过。")
        return END
    return "writer"

def build_graph():
    workflow = StateGraph(AgentState)

    # 添加节点
    workflow.add_node("planner", planner_agent)
    workflow.add_node("researcher", researcher_agent)
    workflow.add_node("writer", writer_agent)
    workflow.add_node("reviewer", reviewer_agent)

    # 设置连线
    workflow.set_entry_point("planner")
    workflow.add_edge("planner", "researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", "reviewer")

    # 条件路由：如果审核未通过则回到writer
    workflow.add_conditional_edges(
        "reviewer",
        router,
        {
            "writer": "writer",
            END: END
        }
    )

    return workflow.compile()

if __name__ == "__main__":
    app = build_graph()
    initial_state = {
        "task": "2024 AI 自动化运营白皮书",
        "revision_count": 0
    }
    
    print("--- 启动多Agent协同系统 ---")
    for output in app.stream(initial_state):
        for key, value in output.items():
            print(f"节点 {key} 处理完成。")
    print("--- 任务执行完毕 ---")
