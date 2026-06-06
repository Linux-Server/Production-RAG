from dotenv import load_dotenv
from langchain_core import __version__ as lc_version
from importlib.metadata import version as get_version
from langchain_openai import ChatOpenAI
load_dotenv()

print(f"LangChain version: {get_version('langchain')}")
print(f"LangChain OpenAI version: {get_version('langchain-openai')}")

def main():
    llm = ChatOpenAI(model="gpt-5-nano")
    res = llm.invoke("Hello!")
    print("Response from GPT-5 Nano:", res)


if __name__ == "__main__":
    main()
