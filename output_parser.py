from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate #for the completion Model
from langchain.output_parsers.json import SimpleJsonOutputParser
from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())

# Specifing the what kind of output we want from the large language model (Term is known as output parser)
json_prompt=PromptTemplate.from_template("Return a JSON object with an 'answer' key that answers the following question: {question}")
# ---

json_parser=SimpleJsonOutputParser()
llmaChatModel=ChatGroq(model="llama-3.1-8b-instant")
 
json_chain=json_prompt|llmaChatModel|json_parser
response=json_chain.invoke({"question":"What is the capital of India?"})


print("Response:",response)

# Custom Parser Example
#Output Parser
#Optionally you can use Pydentic to define a custom output format

from langchain_core.pydantic_v1 import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser

# Pydantic is a Python library that uses type hints to validate, parse, and manage data safely and efficiently.
#Create a class and inherit it with BaseModel which is imported from pydentic
class Joke(BaseModel):
    setup: str = Field( description="The setup of the joke")
    punchline: str = Field(description="The punchline of the joke")

# in the class above creating a two variables

# Passing a class to the pydentic_object parameter of JsonOutputParser
parse=JsonOutputParser(pydantic_object=Joke)

prompt=PromptTemplate(
    template="Answer the user query.\n{format_instructions}\n{query}\n",
    input_variables=["query"],  
    partial_variables={"format_instructions": parse.get_format_instructions()},
)

#what parse.get_format_instructions() is doing?
#Answer : It generates specific instructions for the language model to format its output according to the structure defined in the Joke class.

# Now create a chain

chain=prompt|llmaChatModel|parse
response=chain.invoke({"query":"Tell me a joke."})
print("Custom Parser Response:",response)