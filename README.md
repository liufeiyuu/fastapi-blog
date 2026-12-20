# FastAPI 旅行博客

跟着 [Corey Schafer 的 FastAPI 第一集](https://www.youtube.com/watch?v=7AMjmCTumuo)，从一个返回文章列表的接口开始。示例数据写在 [main.py](main.py) 中。

## 本地运行

使用 Python 3.12 和 [uv](https://docs.astral.sh/uv/)。在仓库根目录执行下面的命令，uv 会按锁文件准备环境。

```sh
uv run --locked fastapi dev main.py
```

已有项目虚拟环境时，也可以直接运行 `.venv/bin/fastapi dev main.py`。

## 第一个请求

1. 打开 [文章列表](http://127.0.0.1:8000/api/posts)，找到标题“京都散步”。
2. 把 `main.py` 里这篇文章的标题换成你喜欢的旅行目的地，保存并刷新页面。
3. 在 [接口文档](http://127.0.0.1:8000/docs) 展开 `GET /api/posts`，点击 **Try it out → Execute**，对照返回的 JSON 和 `get_posts()` 的返回值。

在运行服务的终端按 `Ctrl+C` 停止。

课程参考包括[第一集结束时的源码](https://github.com/CoreyMSchafer/FastAPI-Full-Course/tree/15ecf6e41c9f21ff21c618558798770e24c7d503)和[完整视频](https://www.youtube.com/watch?v=iukOehU5aF4)。学习进度统一记录在 [AI Agent 学习笔记](https://github.com/liufeiyuu/ai-agent-book-notes/blob/main/notes/stage-05-plan.md#执行进度)。
