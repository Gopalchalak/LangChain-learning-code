from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_core.messages import HumanMessage

# chat template

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful Customer Supprt agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}')
])

chat_history = []
# load chat history

with open('Prompt/chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)
#create Prompt


propmt = chat_template.invoke({'chat_history': chat_history, 'query':"What is the capital of France?"}) 
print(propmt.messages)