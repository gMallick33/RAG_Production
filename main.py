from dotenv import load_dotenv
# from langchain_core import __version__ as core_version
# from langgraph.version import __version__ as lg_version
from importlib.metadata import version
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

load_dotenv()

core_version = version("langchain-core")
lg_version = version("langgraph")

print(f"langchain-core version: {core_version}")
print(f"langgraph version: {lg_version}")


def main():
    # Test openai
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=1.9)
    response = llm.invoke("Tell me a joke about programming.")
    print(f"response from ChatOpenAI: {response.content}")

    print(f"setup done")


if __name__ == "__main__":
    main()
