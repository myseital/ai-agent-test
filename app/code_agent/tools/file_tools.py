from langchain_community.agent_toolkits.file_management import FileManagementToolkit

file_toolkit = FileManagementToolkit(root_dir="F:\\projects\\python\\ai-agent\\ai-agent-test\\.temp")
file_tools = file_toolkit.get_tools()