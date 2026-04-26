from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage
from dotenv import load_dotenv
load_dotenv()
model = ChatMistralAI(model="mistral-small-2506",temperature=0.9)
messages = [
    SystemMessage(content="You are working in a tech company")
]
print("--------------TYPE 0 TO EXIT THE APPLICATION------------------")
while True:
    prompt = input("YOU:")
    messages.append(HumanMessage(content=prompt))
    if prompt=="0":
        break
    response=model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("AI:",response.content)
print(messages)
