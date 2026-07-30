md5_path = "./md5.txt"

# Chroma
collection_name = "rag"
persist_directory = "./chroma_db"

# Splitter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "。", "！", "？", "，", ".", "!", "?"]
max_split_char_number = 1000

# 返回前几条匹配的检索结果
top_k = 1
embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"

#session_id
session_config = {
    "configurable":{
        "session_id":"user_001",
    }
}