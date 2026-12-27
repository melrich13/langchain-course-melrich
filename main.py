from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def main() -> None:
    prompt = PromptTemplate.from_template("Greet {name} in a fun, creative way in one short sentence.")
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

    chain = prompt | llm
    response = chain.invoke({"name": "Melrich"})
    
    
    print(response.text)
    #print(response.response_metadata)


if __name__ == "__main__":
    main()