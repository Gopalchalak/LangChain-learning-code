from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.output_parsers import PydanticOutputParser

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

from pydantic import BaseModel, Field

llm = HuggingFaceEndpoint(repo_id="meta-llama/Llama-3.2-1B-Instruct", task="text-generation")

model = ChatHuggingFace(llm=llm)

class Person(BaseModel):
    name: str = Field(description="name of the person")
    age: int = Field(gt=18, description="age of the person")
    city: str = Field(description="name of the city the person belongs to")
    
parser = PydanticOutputParser(pydantic_object=Person)

template = PromptTemplate(template= "generate a fictional person with name, age and city. {place} \n {format_instructions}",
                           input_variables=["place"],
                           partial_variables={"format_instructions": parser.get_format_instructions()}
                )


# chain = template | model | parser
# result = chain.invoke({'place': "indian"})
# print(result)

prompt = template.invoke({"place": "Indian"})
print(prompt)
result = model.invoke(prompt)
final_result = parser.parse(result.content)