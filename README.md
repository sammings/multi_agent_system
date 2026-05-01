# 多Agent协同运营自动化系统

本系统基于 **LangGraph** 构建，实现了从任务拆解、信息调研到文案撰写及审核的闭环流。

## 文件说明
- `main.py`: 系统核心入口，定义了 Agent 之间的拓扑结构和路由逻辑。
- `agents.py`: 定义了各个 Agent 的具体职能（Planner, Researcher, Writer, Reviewer）。
- `.env.example`: 环境变量模板。

## 快速开始
1. 安装依赖：`pip install -r requirements.txt`
2. 配置环境：将 `.env.example` 重命名为 `.env` 并填入你的 API Key。
3. 运行系统：`python main.py`

## 核心逻辑
系统采用了 **反馈循环机制**：Writer 生成的内容必须通过 Reviewer 的审核。如果审核不通过，流程会自动回溯至 Writer 进行修订。
