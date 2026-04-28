from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from langchain_groq import ChatGroq

from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

llm = HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.2-1B-Instruct", task="text-generation")

model = ChatHuggingFace(llm=llm)


parser = JsonOutputParser()

template = PromptTemplate(template= "Give me the name, age and city of the finctional person. \n {format_instructions}",
                           input_variables=[],
                           partial_variables={"format_instructions": parser.get_format_instructions()}
                           )

# prompt = template.format()
# result = model.invoke(prompt)
# final_result = parser.parse(result.content)

## using chain
chain = template | model | parser
result = chain.invoke({})

# print(prompt)
# print(final_result)
# print(type(final_result))
print(result)