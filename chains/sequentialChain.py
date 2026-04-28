from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

prompt1 = PromptTemplate(template= "Write a detail report on /n {topic}",
                         input_variables=["topic"]
                         )


prompt2 = PromptTemplate(template= "Write a 5 pointer summary of following text /n   {text}",
                            input_variables=["text"]
                            )

model = ChatGroq(model="llama-3.3-70b-versatile")
parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({'topic': "Black Hole"})

print(result)
