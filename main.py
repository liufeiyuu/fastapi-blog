from html import escape

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="旅行博客")


posts: list[dict] = [
    {
        "id": 1,
        "author": "小林",
        "title": "京都鸭川散步",
        "content": "从出町柳沿鸭川往南走，傍晚在三条大桥下听人弹吉他。",
        "date_posted": "2026-04-20",
    },
    {
        "id": 2,
        "author": "阿夏",
        "title": "奈良的清晨",
        "content": "清晨穿过奈良公园，几只小鹿正趴在春日大社的石灯笼旁。",
        "date_posted": "2026-04-21",
    },
]


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return f"<h1>{escape(posts[0]['title'])}</h1>"


@app.get("/api/posts")
def get_posts():
    return posts
