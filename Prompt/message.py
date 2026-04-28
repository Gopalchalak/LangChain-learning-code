from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='llama-3.3-70b-versatile', temperature=1.0)

message = [
    SystemMessage(content= 'you are a helpful assistant'),
    HumanMessage(content= 'Tell me about langchain')

]
result = model.invoke(message)
result.content

message.append(AIMessage(content=result.content))

print(message)