from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ('system', 'are a helpful {domain} Expert'),
    ('human', 'Explain in simple term, what is {topic}')
])

prompt = chat_template.invoke({'domain': "Cricket", 'topic': 'Dusra'})

print(prompt.messages)          
      