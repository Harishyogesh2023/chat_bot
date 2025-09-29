 
from fastapi import FastAPI 
from pydantic import BaseModel 
from langgraph.graph import StateGraph 
from langgraph.types import TypedDict 
import openai, os 
 
 
openai.api_key = os.getenv("OPENAI_API_KEY") or 
"sk-proj-r0zlTmpkUjFbhqrmLe74070edcMu9Gi-iH-NuY6fL765KD-scGRi5czWWL-EypjMFDRsu1
 DbSRT3BlbkFJXrzxubhfaL6plbzCuAqKqFa40XLdjlAW0Nfy4aBixeirAKwv1LP_0pBW55NCtLKd
 3-ffj2CYkA" 
 
app = FastAPI() 
 
class ChatState(TypedDict): 
    messages: list[str] 
 
def llm_node(state: ChatState): 
    prompt = " ".join(state["messages"]) 
    response = openai.ChatCompletion.create( 
        model="gpt-3.5-turbo", 
        messages=[{"role":"user","content":prompt}] 
    ) 
    reply = response.choices[0].message["content"] 
    return {"messages": state["messages"] + [reply]} 
 
graph = StateGraph(ChatState) 
graph.add_node("llm", llm_node) 
graph.set_entry_point("llm") 
graph.set_finish_point("llm") 
app_graph = graph.compile() 
 
class UserMessage(BaseModel): 
    text: str 
 
@app.post("/chat") 
async def chat(user_msg: UserMessage): 
    state = {"messages": [user_msg.text]} 
    result = app_graph.invoke(state) 
    return {"reply": result["messages"][-1]} 