from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def main():
    return {
        "message": "Hello World"
    }

@app.get("/welcome/{name}")
def welcome(name: str) -> dict:
    return {
        "message": f"Hello honorary knight {name} !!"
    }