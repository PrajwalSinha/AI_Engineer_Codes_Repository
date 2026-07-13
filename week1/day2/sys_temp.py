import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

#load your api key
load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
  raise ValueError("Where is the API Key")

client=Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
role="user"
prompt="Suggest me a name for my clothing company"
#System message is used to set the context of the conversation. It can be used to instruct the model on how to behave or what role to play in the conversation.
message_system={
  "role":"system",
  "content":"You are a brand manager who suggest name for my food company. Name should be in word"
}
message={
  "role":role,
  "content":prompt
}
messages=[message_system, message]
#Temperature by default is 0 meaning safe.range is 0 to 2. Higher the temperature, more creative the response will be.
response = client.chat.completions.create(model=model,messages=messages,temperature=0)
#print(response)
print("############################")
answer=response.choices[0].message.content
print(answer)
