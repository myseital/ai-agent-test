import os

from langchain_openai import ChatOpenAI
from pydantic import SecretStr

llm_qwen = ChatOpenAI(
    # model="qwen3-coder-plus",
    model="qwen3-max",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    api_key=SecretStr(os.getenv("DASHSCOPE_API_KEY")),
    streaming=True,
)