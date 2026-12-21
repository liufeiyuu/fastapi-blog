# FastAPI 旅行博客

跟着 [Corey Schafer 的 FastAPI 第三集](https://www.youtube.com/watch?v=WRjXIA5pMtk)做一个旅行博客。[列表页](templates/home.html)、[详情页](templates/post.html)和[错误页](templates/error.html)继承同一个 [Jinja2 布局](templates/layout.html)。页面和 JSON 接口共用 [main.py](main.py) 里的游记数据。

## 本地运行

使用 Python 3.12 和 [uv](https://docs.astral.sh/uv/)。在仓库根目录执行下面的命令，uv 会按锁文件准备环境。

```sh
uv run --locked fastapi dev main.py
```

已有项目虚拟环境时，也可以直接运行 `.venv/bin/fastapi dev main.py`。

## 查看文章

- [首页](http://127.0.0.1:8000/)和[全部游记](http://127.0.0.1:8000/posts)共用一个页面。点击标题进入详情页，点击封面查看大图。右上角可切换浅色、深色或跟随系统。详情页的编辑按钮和删除确认框仅供预览。
- [文章列表接口](http://127.0.0.1:8000/api/posts) 返回两篇文章的 JSON。
- [接口文档](http://127.0.0.1:8000/docs) 中可以展开列表或详情接口，点击 **Try it out**，按提示填写参数后点 **Execute** 查看状态码和响应。

在运行服务的终端按 `Ctrl+C` 停止。

## 按 ID 查看一篇游记

FastAPI 根据 `post_id: int` 把路径中的值转成整数。网页和接口都用 `get_post_or_404()` 查找游记。发生错误时，网页显示提示和返回链接，API 则在 JSON 的 `detail` 中说明原因。

| 网页 | JSON 接口 | 状态码 | 原因 |
| --- | --- | --- | --- |
| [/posts/2](http://127.0.0.1:8000/posts/2) | [/api/posts/2](http://127.0.0.1:8000/api/posts/2) | 200 | 找到 ID 为 2 的《奈良的清晨》 |
| [/posts/999](http://127.0.0.1:8000/posts/999) | [/api/posts/999](http://127.0.0.1:8000/api/posts/999) | 404 | 通过校验，查不到游记，抛出 `HTTPException` |
| [/posts/abc](http://127.0.0.1:8000/posts/abc) | [/api/posts/abc](http://127.0.0.1:8000/api/posts/abc) | 422 | 无法转成整数，FastAPI 在调用路由函数前就返回校验错误 |

## 跟踪一次头像请求

```python
app.mount("/static", StaticFiles(directory="static"), name="static")
```

1. 打开首页时，Jinja2 执行 `url_for('static', path='profile_pics/default.jpg')`。它按 `name` 找到上面这条规则，用网址前缀 `/static` 生成[头像地址](http://127.0.0.1:8000/static/profile_pics/default.jpg)，写进 HTML 的 `src`。
2. 浏览器请求这个地址时，`StaticFiles` 从 `directory` 指定的目录读取 [static/profile_pics/default.jpg](static/profile_pics/default.jpg)。目录相对于启动服务时的工作目录。请求不存在的文件会返回 404。

在浏览器开发者工具的 Network 面板刷新首页，搜索 `default.jpg` 就能看到图片请求。样式表和脚本也走同一条规则。

## 资源来源

页面底部列出照片作者和原图链接。照片经缩放，按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可使用。项目本地提供 [Bootstrap 5.3.8 样式表](static/vendor/bootstrap-LICENSE.txt) 和 [Microsoft Fluent Emoji 指南针图标](static/icons/LICENSE.txt)。

课程参考包括[第二集源码](https://github.com/CoreyMSchafer/FastAPI-Full-Course/tree/c44eb650eceaeb163e79c99dd2f6337ad6fd8870)、[第三集源码](https://github.com/CoreyMSchafer/FastAPI-Full-Course/tree/d97136e799bf07259abf83dec11f5416ccfedfe7)和[完整视频](https://www.youtube.com/watch?v=iukOehU5aF4)。学习进度统一记录在 [AI Agent 学习笔记](https://github.com/liufeiyuu/ai-agent-book-notes/blob/main/notes/stage-05-plan.md#执行进度)。
