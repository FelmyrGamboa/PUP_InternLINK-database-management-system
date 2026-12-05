from fastapi import FastAPI
import uvicorn 

app = FastAPI(
    title="PUP InternLINK API", 
    description="Backend API for the PUP InternLINK System",
    version="1.0.0")

# for adding routers needed

@app.get("/")
def root():
    return {
        "message" : "PUP InternLINK API is running successfully."
    }

if __name__ == "__main__": 
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)