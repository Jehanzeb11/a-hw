from fastapi import FastAPI
import uvicorn
import os

app = FastAPI()

@app.get("/read-story")
def read_linguistic_file():
    file_path = "story.txt"
    if not os.path.exists(file_path):
        return {"error": "File not found"}

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    print("\n--- Terminal Output ---\n")
    print(content)
    return {"content": content}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
