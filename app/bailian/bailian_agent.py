from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field

from app.bailian.bailian_common import calc_tools, llm
from app.bailian.bailian_prompt import chat_prompt

class Output(BaseModel):
    args: str = Field("输入的参数")
    result: str = Field("返回的结果")

parser = JsonOutputParser(pydantic_object=Output)
format_instructions = parser.get_format_instructions()

# print(format_instructions)
llm_with_tools = llm.bind_tools(calc_tools)
# 智能体初始化
agent = create_agent(
    tools=calc_tools,
    model=llm_with_tools,
    # code_agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    # verbose=True,
    debug=True,
    # response_format=
)

messages = chat_prompt.format_messages(
    role="计算",
    domain="使用工具进行数学计算",
    question=f"""
请阅读下面的问题，并返回一个严格的 JSON 对象，不要使用 Markdown 代码块包裹！
格式要求：
{format_instructions}

问题：
100+100=？
"""
)

resp = agent.invoke(
    {"messages": messages}
)
print(resp)

# resp = code_agent.astream_events(messages)
# print(resp)

# code_agent.invoke("100+100=?")
# Run the code_agent
# result = code_agent.invoke(
#     {"messages": [{"role": "user", "content": "100+100=？"}]}
# )
# print(result)

# messages = chat_prompt.format_messages(
#     role="计算",
#     domain="使用工具进行数学计算",
#     question="100+100=？"
# )
# print(messages)
#
# resp = code_agent.invoke(messages)
# print(resp)


# resp = code_agent.stream(messages)
# print(resp)
# for chunk in resp:
#     print(chunk.content, end="")