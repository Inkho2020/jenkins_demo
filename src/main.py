import uvicorn
from fastapi import FastAPI
import uvicorn

app = FastAPI()


def run():
    uvicorn.run(app, host="localhost", port=8000)

def main():
    @app.get("/")
    def index():
        return {
            "Hello from jenkins!"
        }
    run()


if __name__ == "__main__":
    main()
