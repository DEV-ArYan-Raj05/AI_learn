#step1:import opeg
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
#step 2: load env file 
load_dotenv()
#step 3: variable for api key and error if not found
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key: 
    raise ValueError("API error");
#step 4: create a client object, model opject 
client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

role ="user"
#prompt = input("enter your prompt:");
prompt ="is MS DHONI known for thrashing RCB?"

message ={
    "role" : role,
    "content" : prompt
}
messages = [message];

response = client.chat.completions.create(model = model, messages = messages)
print(response)

print ("##########################");
answer = response.choices[0].message.content;
print(answer);