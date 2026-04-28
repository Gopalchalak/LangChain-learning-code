
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()



model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)


## 1st prompt  --> detail prompt
template1 = PromptTemplate(template= "Write a detail report on /n {topic}",
                           input_variables=["topic"]
                           )

## 2Nd prompt
template2 = PromptTemplate(template= "Write a 5 line summary of following text /n   {text}",
                           input_variables=["text"]
                           )

parser = StrOutputParser()

chain = template1 | model | template2 | model | parser
 
result = chain.invoke({'topic': "Black Hole"})

print(result)