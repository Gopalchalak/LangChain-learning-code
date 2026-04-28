from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

from langchain_core.prompts import PromptTemplate
from dotenv import  load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()
model1 = ChatGroq(model="llama-3.3-70b-versatile")

llm = HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.2-1B-Instruct", task="text-generation")

model2 = ChatHuggingFace(llm=llm)


prompt1 = PromptTemplate(
    template=" write short and simple notes from the following text /n {text}",
    input_variables=['text']
)


prompt2 = PromptTemplate(
    template=" Generate 5 question answer quiz from follwing text  /n {text}",
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template="merge notes and quiz into one single document /n {notes} /n {quiz}",
    input_variables=['notes', 'quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz': prompt2 | model2 | parser 
    }
)

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain
text = """
Black Hole is a region of spacetime where gravity is so strong that nothing, not even light, can escape from it. The boundary of a black hole is called the event horizon, beyond which events cannot affect an outside observer. Black holes are formed from the remnants of massive stars that have undergone gravitational collapse. They can be classified into three types: stellar black holes, intermediate black holes, and supermassive black holes. Black holes play a crucial role in the evolution of galaxies and the universe as a whole.
"""
result = chain.invoke({'text': text})

print(result)

chain.get_graph().print_ascii()