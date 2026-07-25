import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq 

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError('API KEY KAHA HAIN BHAI')
client = Groq(api_key = my_api_key)
model = "llama-3.3-70b-versatile"
role = 'user'
#structure it

from pydantic import BaseModel
class Ticket(BaseModel):
    name : str
    email : str
    issue : str 

schema = Ticket.model_json_schema()
response_format = {
    "type":"json_object"
}

system_prompt = f"""
Please extract the personal information from Ticket strictly  based on this schema and 
give me a json output 
{schema}
"""

message_system = {
    "role":"system",
    "content":system_prompt
}

text = 'Hello My name is Aditya I am 20 years old and i am very sad about the product it has battery issue , email is abcd@gmail.com , MY GF AND I BROKE UP I AM VERY DANK I MISS HER'
prompt = f"""
Please extract me only important information from this
{text}
"""

message = {
    "role":role,
    "content":prompt
}

messages = [message_system,message]
response = client.chat.completions.create(model = model , messages = messages,response_format=response_format)


answer = response.choices[0].message.content 
#print(answer)

#ISKO PADHTE KAISE HAIN?

import json 
raw_json = answer 
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)

