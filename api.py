from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from engine import ROOT, build, client

app = FastAPI(title='Inexplora')
graph = build()

class Question(BaseModel):
    query: str = Field(min_length=1,max_length=1000)

@app.post('/ask')
def ask(body:Question):
    return graph.invoke(body.model_dump())

@app.get('/mode')
def mode():
    return {'mode':'OpenAI' if client else 'Local'}

if (ROOT/'web/dist').exists():
    app.mount('/',StaticFiles(directory=ROOT/'web/dist',html=True))
