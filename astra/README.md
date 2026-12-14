# Astra Lab · GPT-6.3 案例库与使用规范

[在线浏览](https://jaccen.github.io/Awesome-Agent-Engineering/) · [English site](https://jaccen.github.io/Awesome-Agent-Engineering/?lang=en) · [中文专栏](../docs/gpt-6.3-astra-cn.md) · [English gallery](../docs/gpt-6.3-astra.md) · [案例数据](../data/specials/gpt-6.3-astra.json)

## 使用规范

从顶部导航打开「使用规范」。两份三维制作协议分别根据 Director’s 3D Production Protocol v4.0 和 v3.0 整理。还可按任务选择建模、材质、布光、验真、终帧检查和性能测试模板。工程改造与同题对照由 Astra Lab 编写。全部为社区实践模板，画质与帧率是验收目标。

- 在「项目需求」中写明场景、工具和交付要求，也可点「填入示例」再修改。复制全文和下载 TXT 会将需求放在开头。章节旁的复制按钮只复制该节。
- 输入内容按模板和语言分别保留在当前页面内，刷新即清空。复制权限不足时可在弹窗内手动复制。
- 新增规范时，编辑[规范数据](../data/specials/astra-guides.json)，复用现有条目结构、图标和分组。使用唯一的英文短 ID，保留已有 ID。提供双语标题、简介和分节正文，可选填双语示例。重新构建后用 `guides.html#director-v4` 或 `guides.html?lang=en#director-v3` 检查直达链接。

## 作品投稿

点击网页右上角的「投稿」，或用 [GitHub 投稿表单](https://github.com/jaccen/Awesome-Agent-Engineering/issues/new?template=astra.yml)。填写作品名、创作者、分类、原始链接、作品效果与 Astra 的分工。中英文任选其一，可补充演示或源码。保留标题里的 `[Astra]`，登录 GitHub 并确认提交后才会创建公开 Issue。请勿填写私密链接、联系方式或密钥。

<a name="review"></a>

## 审核与上架

1. @jaccen 在[待审投稿](https://github.com/jaccen/Awesome-Agent-Engineering/issues?q=is%3Aissue%20is%3Aopen%20in%3Atitle%20Astra)中核对原作、署名、素材授权、模型分工和重复收录情况。需要补充时在原 Issue 留言，暂不收录时说明原因并关闭。
2. 审核通过后，按下方「维护案例」整理双语条目和可验证的公开链接，在变更说明中关联投稿编号。Issue、评论、标签和浏览器收藏均不会写入案例库。
3. 检查本地预览与生成的专栏，审核后合入 `main`。Markdown 专栏随合并更新。由 @jaccen 在 `main` 手动运行 **Publish Astra Lab** 发布网页，核验作品链接后关闭投稿。

`CODEOWNERS` 为案例数据和专栏的拉取请求指定审核人。若需强制拦截其他协作者未经审核的合并，在 `main` 分支规则中要求拉取请求和代码所有者批准，并限制绕过权限。

## 预览

在仓库根目录使用 Python 3.12 运行以下命令。

```sh
python scripts/build_astra.py
```

双击 `dist/astra/index.html` 浏览案例，或打开 `dist/astra/guides.html` 离线使用规范。两个文件都自带界面和文本，请放在同一目录以便互相跳转。封面与视频直接从原站加载，需联网。原站不可用时仍可阅读文字和打开来源。构建产物由 Git 忽略。

开发时可在仓库根目录运行 `python -m http.server 8000 --bind 127.0.0.1`，打开 [本地页面](http://127.0.0.1:8000/astra/)。此模式直接读取仓库 JSON。线上版和本地服务支持 `?lang=en#sky-circuit` 形式的链接。双击版复制作者原文链接，以免分享本机路径。

## 管理收藏

- 按 `/` 搜索，输入多个词可同时匹配标题、作者、解析或资源。打开详情后可用左右方向键切换案例，按 Esc 关闭。
- 点击书签后，在详情中记录备注和验证进度。“我的收藏”支持按进度筛选、搜索备注和导出全部收藏为 JSON。导出包括个人备注，分享前请检查。
- 收藏和备注只保存在当前浏览器的本地存储中。取消收藏后保留备注，重新收藏时恢复。清理站点数据会移除记录。双击版、本地服务和 GitHub Pages 不共享记录。

## 维护案例

按[投稿说明](../CONTRIBUTING.md#gpt-63-astra-showcase)编辑唯一的数据源。每条记录有中英双语的结果、解析和验证步骤。用 `category` 指定一个主分类，可选 `3d`、`game`、`video`、`ui`、`code`、`test`。视频可填 `duration`，单位为整秒。精选顺序见 [app.js](app.js) 的 `priority`。其他案例按数据文件顺序展示。

```sh
python scripts/sync_carriers.py
python scripts/validate_kb.py
python scripts/build_astra.py
```

案例线索包括 [Flowith 作品集](https://github.com/flowith-ai/awesome-gpt-6.3-astra)和 [Coolbat 案例索引](https://github.com/coolbat/awesome-gpt-6-3-astra)，交互设计参考 [Astra 6.3 Case Atlas](https://chrishkai.github.io/astra63-cases/?lang=zh-Hans)。详情链接到作者原帖或 GitHub 项目。X 帖文与媒体可通过公开嵌入信息和 FxTwitter 交叉核对，日期按 UTC 记录。模型分工与运行条件采用作者说明，未独立复跑。作品和媒体由原作者或相应权利人持有。

## GitHub Pages 发布

1. 将改动合入默认分支。请包含 `astra/`、`data/specials/gpt-6.3-astra.json`、`data/specials/astra-guides.json`、`scripts/build_astra.py`、`scripts/astra_showcase.py`、`scripts/sync_carriers.py`、双语专栏和 [发布工作流](../.github/workflows/astra-pages.yml)。
2. 打开仓库 **Settings → Pages → Build and deployment**，将 **Source** 设为 **GitHub Actions**。
3. 从 **Actions → Publish Astra Lab → Run workflow** 选择 `main` 并运行。工作流只发布 `dist/astra`，它会占用本仓库的 Pages 根路径。首次上线和后续更新均需手动运行。
4. 从部署摘要进入生成的网址。本站地址为 [Astra Lab](https://jaccen.github.io/Awesome-Agent-Engineering/)。验证英文链接、案例直达、收藏刷新和视频播放。

若已有其他网站使用当前 Pages 根路径，可把生成的两个 HTML 文件一起放到现有站点的独立子目录。参考 [GitHub Pages 自定义工作流说明](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)。

## Quick start

Open `dist/astra/guides.html?lang=en` after building to browse the community templates. Add a brief, copy the prompt or a section, or download a text file. Keep both HTML files together for navigation.

Run `python scripts/build_astra.py` and open `dist/astra/index.html`. For English, choose **EN** or append `?lang=en` to the deployed URL. Covers and videos load from their original hosts. Bookmarks, review status and notes stay in the current browser. For deployment, enable GitHub Actions in the repository’s Pages settings and run **Publish Astra Lab** manually on the default branch.
