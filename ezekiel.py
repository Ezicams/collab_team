# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# load_dotenv()
# model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# chats = [
#     SystemMessage(content="How May I Be Of Assist")
# ]

# while True:
#     user = input("you: ")

#     human_message = HumanMessage(content=user)
#     chats.append(human_message)

#     if user == "exit":
#         break 

#     res = model.invoke(chats)

#     chats.append(AIMessage(content=res.content))

#     print("result:", res.content)

# print("Goodbye!", chats)


from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

chats = [
    SystemMessage(content="How May I Be Of Assist")
]

while True:
    user = input("you: ")

    human_message = HumanMessage(content=user)
    chats.append(human_message)

    if user == "exit":
        break 

    res = model.invoke(chats)

    chats.append(AIMessage(content=res.content))

    print("result:", res.content)

print("Goodbye!", chats)