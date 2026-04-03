from langchain_community.agent_toolkits import FileManagementToolkit
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.mongodb import MongoDBSaver
from langgraph.checkpoint.redis import RedisSaver
from langgraph.prebuilt import create_react_agent

from app.code_agent.model.qwen import llm_qwen
from app.code_agent.tools import file_tools

def create_agent():
    # memory = MemorySaver()

    # agent = create_react_agent(
    #     model=llm_qwen,
    #     tools=file_tools.file_tools,
    #     checkpointer=memory,
    #     debug=True,
    # )

    file_tools = FileManagementToolkit(root_dir="F:\\projects\\python\\ai-agent\\ai-agent-test\\.temp\\code_agent").get_tools()

    # with RedisSaver.from_conn_string("redis://localhost:6379") as memory:
    #     memory.setup()

    # MONGODB_URI = "mongodb://localhost:27017"
    MONGODB_URI = "mongodb://admin:123456@localhost:27017"
    MONGODB_DB = "chat"
    with MongoDBSaver.from_conn_string(MONGODB_URI, MONGODB_DB) as memory:
        agent = create_react_agent(
            model=llm_qwen,
            tools=file_tools,
            checkpointer=memory,
            debug=True,
        )

        # return agent

        config = RunnableConfig(configurable={"thread_id": "1"})

        res = agent.invoke(input={"messages": [("user", "我是Jay，你是谁？")]}, config=config)
        # res = agent.invoke(input={"messages": [("user", "我是谁？")]}, config=config)
        # res = agent.invoke(input={"messages": [("user", "我们刚才聊了什么？")]}, config=config)
        print("=" * 60)
        print(res)
        print("=" * 60)
        memory.close()

def run_agent():
    create_agent()
    # config = RunnableConfig(configurable={"thread_id": "1"})
    # agent = create_agent()
    # resp = agent.invoke(input={"messages": [("user", "Hello World")]}, config=config)
    # print("=" * 60)
    # print(resp)
    # print("=" * 60)

if __name__ == "__main__":
    run_agent()