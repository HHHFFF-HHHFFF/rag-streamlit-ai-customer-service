from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda
from file_history_store import get_history
from vector_store import VectorStoreService
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models import ChatTongyi
import config_data as config

parser = StrOutputParser()

def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)
    return prompt

def format_for_retriever(value):
    # print("-"*30)
    # print(value)
    # print("-"*30)
    return value["input"]

def format_for_prompt_template(value):
    # print("-"*30)
    # print(value)
    # print("-"*30)
    new_value = {}
    new_value["input"] = value["input"]["input"]
    new_value["history"] = value["input"]["history"]
    new_value["context"] = value["context"]
    return new_value

class RagService(object):
    def __init__(self):
        self.vector_service = VectorStoreService(
            DashScopeEmbeddings(model = config.embedding_model_name)
        )
        self.prompt_template = ChatPromptTemplate(
            [
                ("system","以我提供的参考资料为主，简洁和专业的回答用户问题。参考资料:{context}。"),
                ("system","并且我提供如下历史记录:"),
                MessagesPlaceholder("history"),
                ("human","请回答用户提问:{input}。")
            ]
        )
        self.chat_model = ChatTongyi(model=config.chat_model_name)
        self.chain = self.__get_chain()

    def __get_chain(self):
        """获取最终的执行链"""
        retriever = self.vector_service.get_retriever()

        def format_document(docs): #retriever类型为list[Document]，需先由format_document函数转换为str
            if not docs:
                return "无参考资料"
            formatted_str = ""
            for doc in docs:
                formatted_str += f"文档片段：{doc.page_content}\n文档元数据：{doc.metadata}\n\n"
            return formatted_str

        chain = (
            {
            "input":RunnablePassthrough(),"context":RunnableLambda(format_for_retriever)
            | retriever
            | format_document
            }
            | RunnableLambda(format_for_prompt_template)
            | self.prompt_template
            | print_prompt
            | self.chat_model
            | parser
        )

        conversation_chain = RunnableWithMessageHistory(
            chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history",
        )

        return conversation_chain

if __name__ == "__main__":
    res = RagService().chain.invoke({"input":"我身高183cm，体重140斤，皮肤敏感，夏天应该穿什么材质和尺码的衣服"},config.session_config)
    print(res)