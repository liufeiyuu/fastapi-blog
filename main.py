from datetime import date

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exception_handlers import (
    http_exception_handler,
    request_validation_exception_handler,
)
from fastapi.exceptions import RequestValidationError
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from schemas import PostCreate, PostResponse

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
        "cover": "images/1.jpg",
    },
    {
        "id": 2,
        "author": "阿夏",
        "title": "奈良的清晨",
        "content": "清晨穿过奈良公园，几只小鹿正趴在春日大社的石灯笼旁。",
        "date_posted": "2026-04-21",
        "cover": "images/2.jpg",
    },
]


def get_post_or_404(post_id: int):
    for post in posts:
        if post["id"] == post_id:
            return post

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")


@app.get("/", name="home", include_in_schema=False)
@app.get("/posts", name="posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"posts": posts, "title": "游记"},
    )


@app.get("/posts/{post_id}", include_in_schema=False)
def post_page(request: Request, post_id: int):
    post = get_post_or_404(post_id)
    return templates.TemplateResponse(
        request=request,
        name="post.html",
        context={"post": post, "title": post["title"][:50]},
    )


@app.get("/api/posts", response_model=list[PostResponse])
def get_posts():
    return posts


@app.post("/api/posts", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
async def create_post(post: PostCreate):
    new_id = max((item["id"] for item in posts), default=0) + 1
    new_post = {
        **post.model_dump(),
        "id": new_id,
        "date_posted": date.today().isoformat(),
    }
    posts.append(new_post)
    return new_post


@app.get("/api/posts/{post_id}", response_model=PostResponse)
def get_post(post_id: int):
    return get_post_or_404(post_id)


def is_api_request(request: Request) -> bool:
    path = request.url.path
    return path == "/api" or path.startswith("/api/")


def error_page(request: Request, status_code: int, message: str, headers=None):
    return templates.TemplateResponse(
        request=request,
        name="error.html",
        context={"title": status_code, "message": message},
        status_code=status_code,
        headers=headers,
    )


@app.exception_handler(StarletteHTTPException)
async def handle_http_error(request: Request, exc: StarletteHTTPException):
    if is_api_request(request):
        return await http_exception_handler(request, exc)

    message = exc.detail
    if exc.status_code == status.HTTP_404_NOT_FOUND:
        message = "没有找到这篇游记。" if "post_id" in request.path_params else "没有找到这个页面。"
    return error_page(request, exc.status_code, message, exc.headers)


@app.exception_handler(RequestValidationError)
async def handle_validation_error(request: Request, exc: RequestValidationError):
    if is_api_request(request):
        return await request_validation_exception_handler(request, exc)

    message = "游记 ID 必须是整数，例如 1 或 2。"
    return error_page(request, status.HTTP_422_UNPROCESSABLE_CONTENT, message)
