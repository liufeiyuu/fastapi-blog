from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="旅行博客")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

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


@app.get("/", name="home", include_in_schema=False)
@app.get("/posts", name="posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"posts": posts, "title": "游记"},
    )


@app.get("/api/posts")
def get_posts():
    return posts
