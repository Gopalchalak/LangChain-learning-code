from langchain_groq import ChatGroq

from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.prompts import PromptTemplate

from dotenv import load_dotenv
from langchain_core.runnables import RunnableBranch, RunnableLambda, RunnablePassthrough
load_dotenv()
from pydantic import BaseModel, Field
from typing import Literal



model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)



parser = StrOutputParser()


class Feedback(BaseModel):
    sentiment: Literal['positive', 'negative'] = Field(description="The sentiment of the feedback \n ")


parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template="classify the sentiment of the following feedback as positive or negative \n {feedback} \n {format_instructions}",
    input_variables=['feedback'],
    partial_variables={'format_instructions': parser2.get_format_instructions()}
)

classify_chain = (
    RunnablePassthrough.assign(
        sentiment=prompt1 | model | parser2
    )
)

# classify_chain = prompt1 | model | parser2

prompt2 = PromptTemplate(
    template="Write a appropriate response to the this positive feedback \n {feedback}",
    input_variables=['feedback']
)

prompt3 = PromptTemplate(
    template="Write a appropriate response to the this negative feedback \n {feedback}",
    input_variables=['feedback']
)


# branch_chain = RunnableBranch(
#     # Use a dictionary to map 'feedback' to X.sentiment (the string)
#     (lambda X: X.sentiment == 'positive', {"feedback": lambda X: X.sentiment} | prompt2 | model | parser),
#     (lambda X: X.sentiment == 'negative', {"feedback": lambda X: X.sentiment} | prompt3 | model | parser),
#     RunnableLambda(lambda X: "Could not classify the feedback sentiment")
# )

branch_chain = RunnableBranch(
    (lambda X: X["sentiment"].sentiment == 'positive',
     prompt2 | model | parser),

    (lambda X: X["sentiment"].sentiment == 'negative',
     prompt3 | model | parser),

    RunnableLambda(lambda X: "Could not classify the feedback sentiment")
)

chain = classify_chain | branch_chain

result = chain.invoke({'feedback': "this is a very bad  phone, quality not good and battery backup is also very poor"})

print(result)

chain.get_graph().print_ascii()