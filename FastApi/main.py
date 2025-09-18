from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get('/blog')
def index(limit=10, published : bool=True,sort: Optional[str]=None):
    if published:
        return {"message": f"All {limit} published blogs"}
    else:
        return {"message": "notallowed"}
        
    


@app.get('/blog/unpublished')
def unpublished():
    return {"message": "All unpublished blogs"}

@app.get("/about/{id}/comments")
def comments(id: int):
    return {"message": {"This is the about page.", id}}