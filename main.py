from fastapi import FastAPI

app = FastAPI(title="旅行博客")


@app.get("/api/posts")
def get_posts():
    return [{"id": 1, "title": "京都散步"}]
