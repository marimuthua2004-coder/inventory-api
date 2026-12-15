from fastapi import FastAPI

app = FastAPI()

@app.get("/about")
def about():
    return {"project": "Inventory API", "version": "1.0"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello {name}"}