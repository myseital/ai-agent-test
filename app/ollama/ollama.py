from langchain_ollama import ChatOllama


if __name__ == "__main__":
    llm = ChatOllama(
        model="llama4:latest",
        temperature=0,
        # other params...
    )
    # resp = llm.invoke("你是谁？")
    # print(resp)

    messages = [
        (
            "system",
            "You are a helpful assistant that translates English to French. Translate the user sentence.",
        ),
        ("human", "I love programming."),
    ]
    ai_msg = llm.invoke(messages)
    print(ai_msg)
