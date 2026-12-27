from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def main():
    print("Hello from langchain-course!")
    topic = """
        schools in india
    """

    summary_template = """
    given the topic {topic} I want you to create:
    1. A short summary
    2. two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["topic"], template=summary_template
    )

    # llm = ChatOllama(temperature=0, model="gemma3:270m")
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    chain = summary_prompt_template | llm

    response = chain.invoke(input={"topic": topic})
    #print(response.text)
    print(response.content)
    print(response.response_metadata)
    print(response.usage_metadata)

if __name__ == "__main__":
    main()