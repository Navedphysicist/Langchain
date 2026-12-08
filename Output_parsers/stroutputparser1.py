from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


model = ChatOpenAI()


template1 = PromptTemplate(
    template='Write a detailed report on the {topic}',
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Write the 5 points summary of the following text. \n {text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain = template1 | model | parser | template2 | model | parser

result = chain.invoke({'topic': 'Universe'})

print(result)