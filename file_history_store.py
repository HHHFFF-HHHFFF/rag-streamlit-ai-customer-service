import json
import os
from typing import Sequence

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, message_to_dict, messages_from_dict


def get_history(session_id):
    return FileChatMessageHistory(session_id, "./chat_history")

class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self,session_id,storage_path):
        self.session_id = session_id     #会话id
        self.storage_path = storage_path #不同会话id的存储文件，所在的文件夹路径
        #完整的文件路径
        self.file_path = os.path.join(storage_path,self.session_id)

        #确保文件夹存在
        os.makedirs(os.path.dirname(self.file_path),exist_ok=True)

    #向文件中添加json字符串数据
    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        all_messages = list(self.messages) #已有的消息列表
        all_messages.extend(messages)      #新的和已有的合成一个list

        #将数据同步写入到本地文件中
        #类对象写入文件（BaseMessage）不方便，一堆二进制
        #可先将其利用message_to_dict转为字典
        #再利用json的dump方法将字典转为json字符串存入文件中
        new_messages = [message_to_dict(message) for message in all_messages]
        #将数据写入文件
        with open(self.file_path,"w",encoding="utf-8") as f:
            json.dump(new_messages, f, ensure_ascii=False)

    @property
    #从文件中读取所有信息
    def messages(self) -> Sequence[BaseMessage]:
        #当前文件内为一个字典列表
        try:
            with open(self.file_path,"r",encoding="utf-8") as f:
                message_data = json.load(f)
                return messages_from_dict(message_data)
        except FileNotFoundError:
            return []

    #清空文件内容
    def clear(self) -> None:
        with open(self.file_path,"w",encoding="utf-8") as f:
            json.dump([],f)