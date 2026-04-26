import gradio as gr
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.9
)

messages = [
    SystemMessage(content="You are working in a tech company")
]

def chat(prompt, history):
    global messages

    messages.append(HumanMessage(content=prompt))
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))

    return response.content

demo = gr.ChatInterface(fn=chat)

demo.launch()