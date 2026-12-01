# 随机小角图片接口

直接访问 URL 即可生成图片，可用于网页 `<img>`、头像或下载。

## 本地运行

在仓库根目录执行（Python 3.11+）：

```sh
python -m pip install -e .
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8000
```

接口文档：http://127.0.0.1:8000/docs

## 图标生成工作台

后端启动后，在 `frontend` 目录运行 `npm run dev`，访问 `http://127.0.0.1:5173/generator.html`。首页导航、首屏按钮和素材库都提供生成入口。工作台支持选择表情／装饰／配色、预览、随机、撤销、浏览器本地保存与恢复，以及 SVG／PNG 下载。

开发服务和 Vite preview 会将 `/api` 代理至 `127.0.0.1:8000`。正式部署须通过反向代理把 `/api` 指向后端；GitHub Pages 只能展示首页和静态素材，无法独立提供生成服务。也可设置 `VITE_API_BASE` 为以 `/` 结尾的 API 地址；跨域部署时须另外配置后端允许该站点的 CORS。

## 调用

```text
GET /api/avatar/svg
GET /api/avatar/png
GET /api/avatar/svg?seed=alice&size=256
GET /api/avatar/png?seed=alice&size=512
```

```html
<img src="http://127.0.0.1:8000/api/avatar/svg?seed=alice&size=256" alt="小角头像">
```

- `seed`：可选，最多 256 个字符，支持中文。省略时每次请求随机生成，响应禁止缓存；传入时按当前 v1 规则稳定生成，可缓存一天。空字符串也是固定种子。种子通过哈希处理，不会插入 SVG。
- `size`：图片宽度，32–1024 的整数，默认 512。保留小角原有 780:560 的画布比例，高度自动计算。
- 格式为 `svg` 或 `png`，直接返回对应图片类型，支持跨域读取。
- 随机组合沿用现有表情、配色和装饰，以及遮挡、冲突和对比度检查。
- 已有 `POST /api/random` 仍返回可编辑的配置，不受影响。

相同种子的结果依赖当前素材目录和生成规则；如需长期固定文件，请保存生成的图片。

## 部署

GitHub Pages 仅发布静态展厅，不能运行此接口。将本仓库的 Python 后端部署到支持 ASGI 的服务，并将示例中的 `http://127.0.0.1:8000` 替换为后端的 HTTPS 域名。后端运行时需保留仓库中的 `backend`、`scripts` 和 `小角IP` 素材目录。

## 验证

```sh
python -m unittest backend.test_app
```
