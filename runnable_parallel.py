from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence,RunnableParallel


load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-1.5-flash')

prompt1=PromptTemplate(
    template='Generate a tweet about topic {topic}',
    input_variables=['topic']
)

prompt2=PromptTemplate(
    template='Generate a linkedin post about {topic}',
    input_variable=['topic']
)

parser=StrOutputParser()


#RunnableParallel : Initialized in the form of dict
parallel_chain=RunnableParallel({
    'tweet':RunnableSequence(prompt1,model,parser),
    'linkedin':RunnableSequence(prompt2,model,parser)
})

print(parallel_chain.invoke({'topic':'AI'}))