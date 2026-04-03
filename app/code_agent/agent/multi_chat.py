import uuid

from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_message_histories import ChatMessageHistory, FileChatMessageHistory
from langchain_core.runnables import RunnableWithMessageHistory, RunnableSequence

from app.code_agent.model.qwen import llm_qwen
from app.code_agent.prompt.multi_chat_prompts import multi_chat_prompt

# store = {}

def get_session_history(session_id: str):
    # if session_id not in store:
    #     store[session_id] = ChatMessageHistory()
    # print(store)
    # return store[session_id]
    return FileChatMessageHistory(f"{session_id}.json")

file_toolkit = FileManagementToolkit(root_dir="F:\\projects\\python\\ai-agent\\ai-agent-test\\.temp")
file_tools = file_toolkit.get_tools()

llm_with_tools = llm_qwen.bind_tools(tools=file_tools)

# 串行写法1
# chain = multi_chat_prompt.pipe(llm_with_tools).pipe(StrOutputParser())

# 串行写法2
# chain = multi_chat_prompt | llm_with_tools | StrOutputParser()
# chain = multi_chat_prompt | llm_qwen | StrOutputParser()

# 串行写法3
chain = RunnableSequence(
    first=multi_chat_prompt,
    middle=[llm_with_tools],
    last=StrOutputParser()
)


chain_with_history = RunnableWithMessageHistory(
    runnable=chain,
    get_session_history=get_session_history,
    history_messages_key="chat_history",
    input_messages_key="question",
)

# chat_session_id = uuid.uuid4()
chat_session_id = "1"

while True:
    user_input = input("用户：")
    if user_input.lower() == "exit" or user_input.lower() == "quit":
        break

    print("助理：", end="")
    for chunk in chain_with_history.stream(
        {"question": user_input},
        config={"configurable": {"session_id": chat_session_id}},
    ):
        print(chunk, end="")

    print("\n")

# chat_history = ChatMessageHistory()
# chat_history.add_user_message(HumanMessage(content="我是Jay"))

# for chunk in chain.stream({"question": "我是谁？", "chat_history": chat_history.messages}):
#     print(chunk, end="")