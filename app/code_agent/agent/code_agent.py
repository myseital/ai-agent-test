import sys
import time

from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, AIMessage, ToolMessage
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import MemorySaver
from sqlalchemy.util.concurrency import asyncio

from app.code_agent.model.qwen import llm_qwen
from app.code_agent.tools.browser_tools import get_stdio_browser_tools
from app.code_agent.tools.file_tools import file_tools
from app.code_agent.tools.shell_tools import get_stdio_shell_tools


def format_debug_output(step_name: str, content: str, is_tool_call = False) -> None:
    if is_tool_call:
        print(f'🔄 【工具调用】 {step_name}')
        print("-" * 40)
        print(content.strip())
        print("-" * 40)
    else:
        print(f"💭 【{step_name}】")
        print("-" * 40)
        print(content.strip())
        print("-" * 40)

async def run_agent():
    # memory = FileSaver()
    memory = MemorySaver()

    # shell_tools = await get_stdio_shell_tools()
    # rag_tools = await get_stdio_rag_tools()
    browser_tools = await get_stdio_browser_tools()
    tools = file_tools + browser_tools

    prompt = PromptTemplate.from_template(template="""# 角色
    你是一名优秀的工程师，你的名字叫做{name}""")

    agent = create_react_agent(
            model=llm_qwen,
            tools=tools,
            checkpointer=memory,
            debug=True,
            prompt=SystemMessage(content=prompt.format(name="Bot")),
    )

    config = RunnableConfig(configurable={"thread_id": "9"})

    while True:
        user_input = input("用户：")
        if user_input.lower() == "exit" or user_input.lower() == "quit":
            break

        print("\n🤖 助手正在思考...")
        print("=" * 60)

        iteration_count = 0
        start_time = time.time()
        last_tool_time = start_time

        async for chunk in agent.astream(input={"messages": user_input}, config=config):
            iteration_count += 1

            print(f"\n📊 第 {iteration_count} 步执行：")
            print("-" * 30)

            items = chunk.items()

            for node_name, node_output in items:
                if "messages" in node_output:
                    for msg in node_output["messages"]:
                        if isinstance(msg, AIMessage):
                            if msg.content:
                                format_debug_output("AI思考", msg.content)
                            else:
                                for tool in msg.tool_calls:
                                    format_debug_output("工具调用", f"{tool['name']}: {tool['args']}")

                        elif isinstance(msg, ToolMessage):
                            tool_name = getattr(msg, "name", "unknown")
                            tool_content = msg.content

                            current_time = time.time()
                            tool_duration = current_time - last_tool_time
                            last_tool_time = current_time

                            tool_result = f"""🔧 工具：{tool_name}
            📤 结果：
            {tool_content}
            ✅ 状态：执行完成，可以开始下一个任务
            ️⏱️ 执行时间：{tool_duration:.2f}秒"""

                            format_debug_output("工具执行结果", tool_result, is_tool_call=True)

                        else:
                            format_debug_output("未实现", f"暂未实现的打印内容: {chunk}")

        resp = await agent.ainvoke(input={"messages": user_input}, config=config)
        print("助理：", resp['messages'][-1].content)
        print()

# if __name__ == "__main__":
#     run_agent()
    # asyncio.run(run_agent())
# 【必须放在最前面的修复代码】
# if sys.platform.startswith("win"):
#     asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
asyncio.run(run_agent())