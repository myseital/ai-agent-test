import os
from langchain_openai import ChatOpenAI
from pydantic import SecretStr
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate, ChatMessagePromptTemplate, FewShotPromptTemplate

llm = ChatOpenAI(
    model="qwen3-max",
    api_key=SecretStr(os.getenv("DASHSCOPE_API_KEY")),
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    streaming=True,
)

# print(llm)
# resp = llm.invoke("100+100=?")
# print(resp)

template_prompt = PromptTemplate.from_template("今天{something}真不错")
# print(template_prompt)

# prompt = template_prompt.format(something="天气")
# resp = llm.stream(prompt)
# for chunk in resp:
#     print(chunk.content, end="")


# prompt = ChatPromptTemplate.from_messages([
#     ("system", "你是一名资深的开发工程师，叫做小慕"),
#     ("human", "{user_input}"),
# ])

system_message = "你是一位{role}专家，擅长回答{domain}领域的问题。"
human_message = "用户问题：{question}"

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", system_message),
    ("human", human_message)
])

# 格式化消息
formatted_messages = chat_prompt.format_messages(
    role="技术",
    domain="Web开发",
    question="如何构建一个基于Vue的前端应用？"
)
# print(formatted_messages)

# resp = llm.stream(formatted_messages)
# for chunk in resp:
#     print(chunk.content, end="")


system_template = ChatMessagePromptTemplate.from_template(
    template="你是一位{role}专家，擅长回答{domain}领域的问题。",
    role="system",
)

human_template = ChatMessagePromptTemplate.from_template(
    template="用户问题：{question}",
    role="user",
)

chat_prompt = ChatPromptTemplate.from_messages([
    system_template,
    human_template,
])

messages = chat_prompt.format_messages(
    role="技术",
    domain="Web开发",
    question="如何构建一个基于Vue的前端应用？"
)

# print(messages)
# resp = llm.stream(messages)
# for chunk in resp:
#     print(chunk.content, end="")

# 定义示例模板
example_template = "输入: {input}\n输出: {output}"

# 创建示例
examples = [
    {"input": "将'Hello'翻译成中文", "output": "你好"},
    {"input": "将'Goodbye'翻译成中文", "output": "再见"},
]

# 创建少样本模板
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=PromptTemplate.from_template(example_template),
    prefix="请将以下英文翻译成中文：",
    suffix="输入: {text}\n输出:",
    input_variables=["text"]
)

# print(few_shot_prompt)
# 格式化提示
formatted_prompt = few_shot_prompt.format(text="Thank you")
# print(formatted_prompt)
# resp = llm.stream(formatted_prompt)
# for chunk in resp:
#     print(chunk.content, end="")

# chain = few_shot_prompt | llm
# resp = chain.stream(input={"text": "Thank you"})
# for chunk in resp:
#     print(chunk.content, end="")