from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

from langchain_community.document_loaders import WebBaseLoader

load_dotenv()

model =ChatGroq(model="llama-3.3-70b-versatile", temperature=0.9, max_tokens=1000)

prompt = PromptTemplate(
    template="Answer the following question  \n {question} from the following \n {text}",
    input_variables=['question','text']
)

parser = StrOutputParser()

url = """https://www.amazon.in/OnePlus-15R-Snapdragon%C2%AE-Personalised-Game-changing/dp/B0FZT1D63F/ref=sr_1_1_sspa?crid=3TZ5X0PY2ITDT&dib=eyJ2IjoiMSJ9.MQLxG7r8UgpMKh2je4A3CYOeobuljidvrnHB_elukGJEhMWiuem5CnjOauEfjQWTMgxCb9Sv8SoOgR_zjVx66s5FvhMk1ABNwo1Lx34FfHjtd1OqXH5FAWmDBctZorCBAuN5rOQZG08vWRDkuwyMI2uZwgiiccTsitO-nqSw18bA8rRd2jdrJn3-1C0ZVSNmd_RNz0fDs6uKg3IhMuzfvAXtelp7Rntt7k7rsf9p0Uo.KNd5mxghcxKzfsYM7moXOZq1b8Nopf24piH4Lw58y8s&dib_tag=se&keywords=iqoo+15r&qid=1777015975&sprefix=iqoo%2Caps%2C446&sr=8-1-spons&aref=LfQgya39V3&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&psc=1"""
loader = WebBaseLoader(url)

docs = loader.load()


chain = prompt | model | parser

# print(chain.invoke({'question':'what is the price of the this product', 'text':docs[0].page_content}))

print(chain.invoke({'question':'which brand of this product', 'text':docs[0].page_content}))