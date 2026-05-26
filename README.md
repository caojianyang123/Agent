# 智选电脑智能客服

一个基于 ReAct 框架的 AI 智能客服系统，专注于电脑/笔记本/配件的产品推荐、知识问答和使用报告生成。

---

##  功能特性

- **智能产品推荐** - 根据用户预算和使用场景推荐合适的电脑设备
- **专业知识问答** - 基于向量数据库检索，提供准确的产品参数、故障排查、售后政策等信息
- **个人使用报告生成** - 自动生成用户个人电脑购买使用情况报告与保养建议
- **地理位置感知** - 支持基于用户位置的配送和售后网点查询
- **ReAct 思考推理** - 采用 "思考→行动→观察→再思考" 流程，实现自主工具调用

---

##  技术栈

### 核心框架
- **Streamlit** - Web 交互界面
- **LangChain** - AI Agent 框架（langchain-core, langchain-community）
- **ReAct Agent** - 推理与行动循环的智能体

### AI 模型
- **通义千问 (Qwen3-Max)** - 大语言模型
- **DashScope Embeddings (text-embedding-v4)** - 向量嵌入模型

### 向量数据库
- **ChromaDB** - 本地向量存储与检索

### 其他依赖
- PyYAML - 配置文件解析
- Chroma - 向量数据库客户端

---

## 📂 项目结构

```
电脑选择Agent项目/
├── agent/                  # Agent 核心逻辑
│   ├── react_agent.py      # ReAct Agent 实现
│   └── tools/              # 工具函数
│       ├── agent_tools.py      # 7个核心工具
│       └── middleware.py       # 中间件（日志、提示词切换）
├── rag/                    # RAG 检索增强生成
│   ├── 向量存储vector_store.py     # ChromaDB 向量库服务
│   └── 总结回复rag_service.py      # RAG 总结服务
├── model/                  # 模型工厂
│   └── 工厂模型factory.py          # 聊天模型与嵌入模型工厂
├── config/                 # 配置文件
│   ├── agent.yml           # Agent 配置
│   ├── chroma.yml          # ChromaDB 配置
│   ├── prompts.yml         # 提示词路径配置
│   └── rag.yml             # 模型名称配置
├── prompts/                # 提示词模板
│   ├── main_prompt.txt     # 主系统提示词
│   ├── rag_summarize.txt   # RAG 总结提示词
│   └── report_prompt.txt   # 报告生成提示词
├── data/                   # 知识库数据
│   ├── external/           # 外部用户数据
│   │   └── records.csv     # 用户购买使用记录
│   ├── 台式机组装指南.txt
│   ├── 笔记本电脑选购指南.txt
│   ├── 电脑配置知识.txt
│   ├── 常见故障排除.txt
│   ├── 电脑使用维护.txt
│   └── 售后保修政策.txt
├── utils/                  # 工具类
│   ├── 配置文件处理config_handler.py
│   ├── 提示词加载工具prompt_loader.py
│   ├── 路径工具path_tool.py
│   ├── 日志工具logger_handler.py
│   └── 文件处理file_handler.py
├── logs/                   # 日志文件目录
├── chroma_db/              # ChromaDB 持久化目录
└── app.py                  # Streamlit 主应用
```

---

## 🚀 快速开始

### 环境要求
- Python 3.12+
- 通义千问 API Key（DASHSCOPE_API_KEY）

### 安装步骤

#### 1. 克隆项目
```bash
cd D:\Agent\电脑选择Agent项目
```

#### 2. 创建虚拟环境
```bash
py -m venv .venv
.venv\Scripts\Activate.ps1
```

#### 3. 安装依赖
```bash
pip install streamlit langchain langchain-core langchain-community langchain-chroma langchain-text-splitters chromadb pyyaml dashscope
```

#### 4. 配置 API Key
```powershell
$env:DASHSCOPE_API_KEY="你的API密钥"
```

或在系统中设置永久环境变量。

#### 5. 启动应用
```bash
streamlit run app.py
```

访问 http://localhost:8501 即可使用。

---

##  使用示例

### 1. 产品推荐
```
用户：预算5000左右，推荐一款适合编程的笔记本
```

### 2. 知识问答
```
用户：电脑蓝屏了怎么办？
用户：笔记本电池一般能用几年？
```

### 3. 生成个人报告
```
用户：给我生成我的使用报告
```

系统将自动：
1. 获取用户 ID
2. 获取当前月份
3. 调用上下文注入工具
4. 查询用户购买记录
5. 生成个性化报告

---

## 🔧 核心工具说明

| 工具名称 | 功能描述 | 入参 | 出参 |
|---------|---------|------|------|
| `rag_summarize` | 从向量库检索电脑专业知识 | query（检索词） | 专业资料内容 |
| `recommend_product` | 根据需求推荐产品 | query（需求描述） | 推荐产品及价格 |
| `get_user_location` | 获取用户所在城市 | 无 | 城市名称 |
| `get_user_id` | 获取用户唯一标识 | 无 | 用户ID（如"1001"） |
| `get_current_month` | 获取当前月份 | 无 | 月份（如"2026-05"） |
| `fetch_external_data` | 查询用户购买记录 | user_id, month | 结构化购买记录 |
| `fill_context_for_report` | 注入报告生成上下文 | 无 | 无返回值 |

---

## 📊 数据说明

### 用户数据
项目包含 10 个虚拟用户（ID: 1001~1010）从 2026年1月至5月的购买使用记录，涵盖：
- 产品类型与配置
- 使用评分与用途
- 售后记录
- 用户评价

### 知识库
6 个专业文档已加载至向量数据库：
- 电脑配置知识
- 选购指南
- 故障排除
- 使用维护
- 售后政策
- 组装指南

---

##  配置文件说明

### chroma.yml
```yaml
collection_name: agent           # 向量库集合名称
persist_directory: chroma_db     # 持久化目录
k: 3                             # 检索返回数量
data_path: data                  # 知识库文件路径
chunk_size: 200                  # 文本分片大小
chunk_overlap: 20                # 分片重叠大小
```

### rag.yml
```yaml
chat_model_name: qwen3-max                    # 聊天模型
embedding_model_name: text-embedding-v4       # 嵌入模型
```

---

## 🐛 常见问题

### 1. 虚拟环境路径报错
**问题**：`Fatal error in launcher: Unable to create process using ...`  
**解决**：删除旧虚拟环境重新创建
```bash
deactivate
Remove-Item -Recurse -Force .venv
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. PowerShell 执行策略限制
**问题**：无法激活虚拟环境  
**解决**：
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Python 命令不可用
**问题**：`python` 命令无法识别  
**解决**：使用 `py` 启动器代替 `python`

---

##  许可证

本项目仅供学习交流使用。

---

## 🙏 致谢

- Streamlit 团队
- LangChain 社区
- 通义千问（DashScope）

---

**Made with ❤️ by 小洋**
