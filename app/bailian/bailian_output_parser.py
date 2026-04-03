from langchain_core.output_parsers import StrOutputParser, CommaSeparatedListOutputParser, JsonOutputParser
from langchain.output_parsers import BooleanOutputParser, DatetimeOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.bailian.bailian_common import chat_prompt_template, llm

# 纯文本
str_parser = StrOutputParser()
str_chain = chat_prompt_template | llm | str_parser
# resp = str_chain.invoke(input={
#     "role": "计算",
#     "domain": "数学计算",
#     "question": "100*100=?",
# })
# print(resp)

# 分号
comma_parser = CommaSeparatedListOutputParser()
comma_parser_instructions = comma_parser.get_format_instructions()
comma_chain = chat_prompt_template | llm | comma_parser
# resp = comma_chain.invoke(input={
#     "role": "计算",
#     "domain": "数学计算",
#     "question": "apples, bananas, oranges",
# })
# print(resp)

# 布尔值
boolean_parser = BooleanOutputParser()

# 布尔值校验
boolean_chain = llm | boolean_parser
# resp = boolean_chain.invoke("""
# 要求：仅返回 YES 或者 NO
# --
# 问题：“你好”这句话是否包含敏感信息？
# """)
#
# print(resp)

parser = DatetimeOutputParser()
instructions = parser.get_format_instructions()

prompt = ChatPromptTemplate.from_messages([
    ("system", f"必须按照以下格式返回日期时间：{instructions}"),
    ("human", "请将以下自然语言转换为标准日期时间格式：{text}")
])

chain = prompt | llm | parser

resp = chain.invoke({"text": "二零二五年五月一日上午十点十分"})

print(resp)