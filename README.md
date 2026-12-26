# MindWeaver · 基于大模型的多源资料结构化导图生成与可视化编辑系统

一句话把主题、上传/粘贴的资料或已有导图变成一张可自由缩放编辑的思维导图：四段式 AI 生成链（① 骨架 → ② 结构 → ③ 说明 → ④ 实时参考链接）接任意 OpenAI Chat Completions 兼容模型（本机默认 DeepSeek），第 ④ 阶段用**国内信源优先的网页搜索**实时检索并把真实网页按相关系数挂到节点上；本地知识库是**另一套独立逻辑**，只收录你主动「转化为知识库」的资料。

核心算法（TF-IDF 关键短语、相似度去重、树形分层 + 力导向布局、布局质量指标、字符 bigram + TF-IDF 检索、可解释相关性护栏）全部用 Python 标准库实现，**本地规则链路完全离线可跑**；未配置模型时自动降级为规则生成并在界面明确标注，不冒充 AI 结果。**生成一律手动触发**：写主题/放资料 → 点「生成导图」；刷新只恢复上次打开的标签页，绝不自动生成。

## 一、快速开始（3 步）

```bash
# 1. 安装后端依赖（Python 3.10+，实测 3.13 / 3.14 均可）
python -m pip install -r requirements.txt

# 2. 启动服务（前端已构建好，无需 npm 即可打开界面）
python -m uvicorn backend.api:app --host 127.0.0.1 --port 8000
# Windows 可直接双击 run.bat；Linux/macOS 用 ./run.sh
# 两个脚本都会先自检依赖，缺了会自动安装 requirements.txt

# 3. 浏览器打开 http://127.0.0.1:8000
```

若终端提示 `No module named 'fastapi'`，说明依赖不在当前 `python` 上，用 `python -m pip install -r requirements.txt` 装到启动用的同一解释器；国内网络可加 `-i https://pypi.tuna.tsinghua.edu.cn/simple`。

## 二、界面与功能

整体是一套桌面软件式工作台：**顶栏工具栏 → WPS 式文档标签条 → 左侧 AI 智能体 + 中央画布 + 右侧属性面板 → 底部状态栏**。

- **文档标签条**：每个标签是一张导图，`＋` 追加新空白标签并保留已有标签，`⌄` 列出全部标签；点标签切换、`✕` 只关自己那张；打开的标签列表存在浏览器本地存储，刷新后按多标签恢复（只读数据、不触发生成）。
- **顶栏**：中心主题 / 分支主题 / 撤销 / 重做 / 重新布局；「插入 ⌄」放上传文档、粘贴材料、导入导图、AI 分析当前资料、知识点导图；「导出 ⌄」= SVG 矢量图 / Markdown 大纲 / 参考链接清单 / JSON 任务数据，点击先弹「选择保存位置」再写入（不支持保存选择器的浏览器回退普通下载）；「⚙ 生成参数」放图型（思维导图 / 流程图 / 鱼骨图）、去重阈值、布局迭代；`◧ 面板` 收起/展开右侧栏；「模型服务」「分享」。
- **AI 智能体（左栏）**：引导步骤、生成对话回放（四段式每阶段一条气泡，SSE 流式出现）、会话与上下文折叠、快捷指令、底部固定输入区；支持多轮追问，模型可输出 `mindmap-patch` 补丁增删改节点，**补丁新增分支强制挂在选中节点下**，应用后自动做定向网页检索补料。
- **画布**：SVG `viewBox` 视口变换，滚轮以指针为锚缩放（1.5%–600%）、拖空白平移、拖节点改位置（拖拽期间全局禁用文本选区）；白色中心主题 + 按一级分支分色的实心分支 + 同色曲线；首屏自动取「中心主题 + 全部一级分支」的总览比例；底部可开大纲抽屉与全图导航小地图，缩放百分比与状态栏双向同步。
- **右侧属性面板**：四个主页签 —— **节点**（标签编辑、增删节点、原文溯源、参考链接、关联知识点）、**资料**（资料覆盖卡、挂接诊断、当前导图引用、知识库全库折叠区）、**网页搜索**（国内信源优先，三档检索范围、逐源诊断、搜到的资料可「⭐ 转化为知识库」）、**知识库**（方向筛选、检索问答、知识点/链接/方向的增删改查、按方向生成导图）；「更多 ⌄」= 项目统计与质量指标 / 查看生成对话 / 打开大纲 / 模型服务设置。页签行末尾的 `»` 可把整块面板收起，收起后右边缘有「‹ 属性面板」把手一键展开。
- **底部状态栏**：状态提示、大纲、全图导航、缩放菜单、模型配置状态。
- **导出**：全部走附件响应（`Content-Disposition: attachment` + RFC 5987 中文文件名），支持选择保存目录。

## 三、参考链接与知识库（两条独立链路）

1. **导图参考链接只来自网页搜索**：生成第 ④ 阶段按主题与每条一级分支的专属英文检索词，向国内优先的网页源（360 搜索 / 必应中国 / DeepSeek Web Search，Bing 国际版与学术/代码源只作补充）实时检索；命中只以候选编号交给模型挂接，**模型不允许自己写 URL**；每条挂接都要过 `relevance.py` 的可解释护栏（节点词面 / 跨语言英文术语 / 分支定向 / 节点定向 / 中文词块），零证据或低于门槛一律剔除，仍缺资料的节点用自己的检索词定向补检索；每条引用带相关度与匹配依据，画布节点上有引用角标。
2. **知识库独立运作**：网页搜索到的资料由你点「⭐ 转化为知识库」才入库（新建知识点或追加到已有知识点），可在「知识库」页增删改查；知识库**不会**反向给导图节点塞链接。内置示例数据为 **4 个方向 / 12 个知识点 / 24 条参考链接**（`backend/data/ai_knowledge.json`，可整库替换或逐条编辑）。

## 四、目录结构

```
MindWeaver/
├─ backend/
│  ├─ api.py                  FastAPI 路由（50 个，见第六节）
│  ├─ mindweaver/
│  │  ├─ parsers.py           多格式资料解析（md/txt/html/docx/pdf/图片）
│  │  ├─ extractor.py         关键短语、来源块与真实链接抽取
│  │  ├─ pipeline.py          规则流水线：解析 → 建树 → 去重 → 关联 → 布局
│  │  ├─ generator.py         四段式 AI 生成（骨架/结构/说明/引文逐字核验）
│  │  ├─ external.py          网页与学术检索源（国内优先、逐源诊断）
│  │  ├─ relevance.py         可解释相关性护栏
│  │  ├─ links.py             分支分批挂接 + 定向补检索
│  │  ├─ knowledge.py         知识点库：检索、问答、CRUD、收藏
│  │  ├─ chat.py              AI 多轮对话、补丁应用与会话存储
│  │  ├─ layout.py            tree / flowchart / fishbone 三种布局与质量指标
│  │  ├─ dedup.py             同层近似节点合并
│  │  ├─ importer.py          外部导图导入（json/md/opml/xmind/freemind/puml）
│  │  ├─ export.py            SVG / 大纲 / 参考链接 Markdown 导出
│  │  ├─ llm.py               模型适配层（OpenAI 兼容，页面设置优先）
│  │  ├─ store.py             任务 SQLite 存储
│  │  └─ textutil.py          HTML 实体解码兜底
│  ├─ data/                   tasks.db / chat.db / ai_knowledge.json / uploads
│  └─ static/                 前端构建产物（npm run build 输出）
├─ frontend/                  Vue 3 + TypeScript + Vite
│  └─ src/
│     ├─ App.vue              工作台主界面
│     ├─ api.ts / types.ts    接口封装与类型
│     └─ components/MindMapCanvas.vue   画布（缩放/平移/拖拽/小地图）
├─ tests/                     165 个单元测试（unittest）
├─ run.bat / run.sh           一键安装依赖并启动
└─ requirements.txt
```

## 五、前端构建与测试

```bash
cd frontend && npm install && npm run build      # 产物写入 backend/static
python -m unittest discover -s tests             # 165 项全部通过
```

## 六、REST API 一览（50 个）

| 分组 | 接口 |
| --- | --- |
| 健康检查 | `GET /api/health` |
| 知识点库 | `GET /api/knowledge/stats`、`GET /api/knowledge/directions`、`GET /api/knowledge`、`POST /api/knowledge/answer`、`GET /api/knowledge/{kid}`、`GET /api/knowledge/{kid}/related`、`POST /api/knowledge`、`POST /api/knowledge/collect`、`PATCH /api/knowledge/{kid}`、`DELETE /api/knowledge/{kid}`、`POST/PATCH/DELETE /api/knowledge/{kid}/references`、`POST/PATCH/DELETE /api/directions...` |
| 参考链接 | `GET /api/references`、`GET /api/references/markdown`、`GET /api/references/live` |
| 资料输入 | `POST /api/upload`、`POST /api/text`、`POST /api/import` |
| 生成 | `POST /api/generate/prompt`、`POST /api/generate/analyze`、`POST /api/generate/stream`、`POST /api/generate/knowledge` |
| 任务与编辑 | `POST /api/tasks`、`GET /api/tasks`、`GET /api/tasks/{tid}`、`PATCH /api/tasks/{tid}/nodes`、`PATCH /api/tasks/{tid}/shape`、`POST /api/tasks/{tid}/link`、`GET /api/tasks/{tid}/conversation` |
| 参考链接刷新/导出 | `GET /api/tasks/{tid}/references`、`POST /api/tasks/{tid}/references/refresh`、`GET /api/tasks/{tid}/references/markdown`、`GET /api/tasks/{tid}/svg`、`GET /api/tasks/{tid}/markdown`、`GET /api/tasks/{tid}/json` |
| 多轮对话 | `POST /api/chat/sessions`、`GET /api/chat/sessions`、`GET /api/chat/sessions/{sid}`、`POST /api/chat/sessions/{sid}/message`、`POST /api/chat/sessions/{sid}/apply`、`DELETE /api/chat/sessions/{sid}` |
| 模型服务 | `GET /api/model/status`、`POST /api/model/settings`、`POST /api/model/settings/clear`、`POST /api/model/test` |

## 七、参数与可复现性

| 配置项 | 默认值 | 说明 |
| --- | --- | --- |
| `strategy` | `rule` | 规则离线抽取 |
| `shape` | `mindmap` | `mindmap` / `flowchart` / `fishbone` |
| `dedup_threshold` | 0.85 | 同层近似节点合并阈值 |
| `layout_iterations` | 60 | 力导向微调迭代次数 |
| `kb_threshold` | 0.5 | 节点关联知识点最低匹配度 |
| `MINDMAP_LLM_MODE` | `demo` | `model` 走在线模型 |
| `MINDMAP_LLM_BASE_URL` / `_API_KEY` / `_MODEL` | 空 | Chat Completions 兼容端点 / 密钥 / 模型名 |
| `MINDMAP_LLM_MODEL_DEEP` | 空 | 「深度思考」开关使用的模型 |
| `FULL_TEXT_MATERIAL_CHARS` | 50 000 | 材料不超过该字数整份进上下文 |

同一资料、同一参数重复生成的结构与布局完全一致；任务、参数、结构、参考链接与运行日志落 SQLite（`backend/data/tasks.db`）。

## 八、工程概况

| 项目 | 现状 |
| --- | --- |
| 后端功能模块 | 18 个（`backend/mindweaver/*.py`：抽取、去重、布局、链接、知识库、相关性护栏、存储等） |
| REST 接口 | 50 个（另有 `/` 与 `/assets/*` 承载前端静态页） |
| 单元测试 | 165 项，`python -m unittest discover -s tests` 全部通过 |
| 前端构建 | `index-*.js` 172.47 kB、`index-*.css` 20.48 kB（已构建入 `backend/static/`） |
| 知识库示例数据 | 4 个方向 / 12 个知识点 / 24 条参考链接（8 篇论文、15 份官方文档、1 个仓库） |
| 样例产物 | `samples/output/`：67 个节点 / 66 条边，参考链接 24 条（引用覆盖率 0.8507） |
| 评测指标 | `eval/result.json`：层级与父子关系准确率 1.0、重叠率 0.0、交叉边 0、三图型一致 1.0、检索 top1 1.0（12 条查询） |

