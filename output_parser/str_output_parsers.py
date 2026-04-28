from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from langchain_groq import ChatGroq

from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.2-1B-Instruct", task="text-generation")

model = ChatHuggingFace(llm=llm)

# model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)


## 1st prompt  --> detail prompt

template1 = PromptTemplate(template= "Write a detail report on /n {topic}",
                           input_variables=["topic"]
                           )





## 2Nd prompt

template2 = PromptTemplate(template= "Write a 5 line summary of following text /n   {text}",
                           input_variables=["text"]
                           )

prompt1 = template1.invoke({'topic': "Black Hole"})
result = model.invoke(prompt1) 


prompt2 = template2.invoke({'text': result.content})

result = model.invoke(prompt2)

print(result.content)