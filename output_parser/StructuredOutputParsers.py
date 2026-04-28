from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from langchain_groq import ChatGroq

from langchain_classic.output_parsers import StructuredOutputParser, ResponseSchema
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.2-1B-Instruct", task="text-generation")

model = ChatHuggingFace(llm=llm)

## schema

schema = [
    ResponseSchema(name='fact1', description="fact 1 about the topic"),
    ResponseSchema(name='fact2', description="fact 2 about the topic"),
    ResponseSchema(name='fact3', description="fact 3 about the topic")
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(template= "Write 3 facts about the {topic} \n {format_instructions}",
                            input_variables=["topic"],
                            partial_variables={"format_instructions": parser.get_format_instructions()}
                            )


chain = template | model | parser
result = chain.invoke({'topic': "Black Hole"})
print(result)
# result = chain.invoke({'topic': "Black Hole"})

# prompt = template.invoke({'topic': "Black Hole"})

# result = model.invoke(prompt)

# final_result = parser.parse(result.content)

# print(final_result)