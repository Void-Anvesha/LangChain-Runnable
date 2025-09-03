from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence,RunnableParallel,RunnablePassthrough


load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-1.5-flash')

passthrough=RunnablePassthrough()

print(passthrough.invoke(2))

 