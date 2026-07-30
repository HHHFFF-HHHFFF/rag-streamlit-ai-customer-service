# 基于 RAG 和 Streamlit 的 AI 客服

一个面向商品咨询场景的 RAG（检索增强生成）客服示例。项目使用通义千问完成对话和文本向量化，使用 Chroma 保存知识库向量，并通过 Streamlit 提供客服问答与知识库上传页面。

## 功能

- 上传 UTF-8 编码的 TXT 文档并自动切分、向量化和入库
- 基于 Chroma 检索相关知识片段后生成客服回答
- 将每个会话的历史消息保存到本地
- 提供独立的客服对话页面与知识库管理页面

## 架构

```text
TXT 文档 → 文本切分 → DashScope Embeddings → Chroma
用户问题 → 向量检索 → 提示词 + 历史会话 → Qwen → Streamlit 页面
```

## 环境要求

- Python 3.10+
- 通义千问（DashScope）API Key

安装依赖：

```bash
pip install -r requirements.txt
```

在启动应用前配置 DashScope API Key：

```powershell
$env:DASHSCOPE_API_KEY = "your_api_key"
```

密钥仅应保存在环境变量或本地密钥管理工具中，不要写入代码或提交到仓库。

## 使用方式

在项目目录中启动客服页面：

```bash
streamlit run app_qa.py
```

启动知识库上传页面：

```bash
streamlit run app_file_uploader.py
```

首次使用时，先通过上传页面导入 TXT 文档，再打开客服页面进行问答。`data/` 目录包含可用于测试的示例知识库文本。

## 配置

主要配置位于 `config_data.py`：

- `embedding_model_name`：向量模型，默认 `text-embedding-v4`
- `chat_model_name`：对话模型，默认 `qwen3-max`
- `persist_directory`：Chroma 本地持久化目录
- `chunk_size` / `chunk_overlap`：文本切分参数

`chroma_db/`、`chat_history/` 与 `md5.txt` 都是运行时生成的本地状态，已被 Git 忽略。

## 目录说明

```text
├── app_qa.py                # Streamlit 客服问答页面
├── app_file_uploader.py     # Streamlit 知识库上传页面
├── knowledge_base.py        # 文档切分、去重与向量入库
├── vector_store.py          # Chroma 检索服务
├── rag.py                   # RAG 对话链
├── file_history_store.py    # 本地会话历史存储
├── config_data.py           # 模型与检索配置
├── data/                    # 示例知识库
└── requirements.txt         # Python 依赖
```

## 注意事项

- 当前上传页面仅接收 `.txt` 文件，并按 UTF-8 解码。
- 运行过程中会产生本地 Chroma 索引和会话数据；如需重建知识库，可先备份后删除这些运行时目录。
- DashScope 与模型调用会产生相应的 API 用量费用。
