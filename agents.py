
import os
from typing import TypedDict, Annotated, List
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage

# 定义状态
class AgentState(TypedDict):
    task: str
    plan: List[str]
    research_results: str
    content: str
    review_feedback: str
    revision_count: int

# 简单的LLM调用封装 (需配置环境变量)
llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

def planner_agent(state: AgentState):
    print("[Planner] 正在拆解任务...")
    # 模拟任务拆解逻辑
    return {"plan": ["搜集行业动态", "撰写运营文案", "合规性自检"]}

def researcher_agent(state: AgentState):
    print("[Researcher] 正在搜集信息...")
    task = state['task']
    # 实际场景中这里可以调用搜索工具
    return {"research_results": f"搜集到关于 '{task}' 的关键数据：市场增长率 15%，主要竞争对手 3 家。"}

def writer_agent(state: AgentState):
    print("[Writer] 正在生成内容...")
    research = state['research_results']
    content = f"根据调研结果：{research}\n\n本文案旨在提升用户对自动化的认知..."
    return {"content": content}

def reviewer_agent(state: AgentState):
    print("[Reviewer] 正在审核内容...")
    content = state['content']
    if len(content) < 30:
        return {"review_feedback": "REJECT: 内容太短，请补充细节。"}
    return {"review_feedback": "APPROVED"}
