# AI 知识点导览（含参考链接）

## 智能知识库与信息处理
涉及技术：RAG、文档解析、向量数据库、语义检索、信息抽取、知识图谱。参考场景：课程知识问答、科研论文阅读与分析、智能文档处理、自动化报告生成。
### 文档解析与结构化中间表示（K07，难度 2）
把 PDF/Word/Markdown/HTML/图片统一解析为带位置信息的中间块，保留标题级别、页码与字符区间，为结构抽取和溯源提供统一输入。
关键技术：版面与标题层级识别、中间表示 Block、位置信息保留。
关联知识点：K08、K12、K35。
- 参考链接：PyMuPDF 文档 https://pymupdf.readthedocs.io/
- 参考链接：python-docx 文档 https://python-docx.readthedocs.io/

### 文本切分与 TF-IDF / BM25 检索（K08，难度 2）
按章节或固定窗口切分文本，用词频-逆文档频率或 BM25 做离线相关性打分；无需向量模型即可实现稳定、可复现的稀疏检索。
关键技术：分块与去停用词、TF-IDF 余弦、BM25 排序。
前置知识点：K07。
关联知识点：K09、K10。
- 参考链接：scikit-learn 文本特征提取 https://scikit-learn.org/stable/modules/feature_extraction.html
- 参考链接：Okapi BM25 https://en.wikipedia.org/wiki/Okapi_BM25

### 向量嵌入与语义检索（K09，难度 3）
把文本映射为向量并用近似最近邻检索语义相近片段，弥补关键词检索的同义与改写盲区；需权衡嵌入维度、索引与本地算力。
关键技术：嵌入模型、向量库、近似最近邻。
前置知识点：K08。
关联知识点：K10、K34。
- 参考链接：Sentence-BERT https://arxiv.org/abs/1908.10084
- 参考链接：FAISS 向量检索库 https://github.com/facebookresearch/faiss

### RAG 检索增强生成（K10，难度 3）
先检索资料再把命中片段连同问题交给模型，使回答有据可依并降低幻觉；关键是检索质量、片段去重、引用标注与无模型时的兜底。
关键技术：检索—重排—生成链路、引用标注、无模型降级。
前置知识点：K08、K09。
关联知识点：K12、K38。
- 参考链接：RAG 原始论文（Lewis et al.） https://arxiv.org/abs/2005.11401
- 参考链接：Labor-Law：法条检索增强问答 https://github.com/0623som7/Labor-Law-AI-Advisory-System

### 信息抽取与知识图谱（K11，难度 3）
从非结构化文本中抽取实体、关系与层级，构建无环节点树或图结构；涉及相似度去重、冲突消解与增量更新，是导图生成的核心。
关键技术：关键短语抽取、相似度去重、无环树构建。
前置知识点：K07、K08。
关联知识点：K12、K31。
- 参考链接：RDF 1.1 概念与抽象语法 https://www.w3.org/TR/rdf11-concepts/
- 参考链接：NetworkX 图算法文档 https://networkx.org/documentation/stable/

### 引用溯源与可核验生成（K12，难度 2）
为每个生成节点挂 source_refs（来源+引文+页码或字符区间），点开可跳回原文并高亮；用引用覆盖率、引文逐字一致率量化可信度。
关键技术：source_refs 数据结构、字符区间定位、引用覆盖率指标。
前置知识点：K07。
关联知识点：K10、K42。
- 参考链接：genai-mindmap：节点引用覆盖率 69.6%–86% https://github.com/c3502419401-chen/genai-mindmap
- 参考链接：Lyceum：AI 引用护栏与假引用拦截 https://github.com/skwdng/Lyceum

## 课程参考项目
- DebateForge：https://github.com/bingqilin456/DebateForge（Go + Gin + Eino + Vue 3）
  - 可借鉴：BYOK 自带模型密钥与加密存储
  - 可借鉴：SSE 流式输出
  - 可借鉴：五维雷达与深度复盘报告
  - 可借鉴：评测集量化评分有效性
  - 可借鉴：ELO 难度匹配
- Bababoi-Learning-Machine：https://github.com/plmt3742/Bababoi-Learning-Machine（FastAPI + Vue 3 + SQLite/MySQL）
  - 可借鉴：错题转同类题三段生成
  - 可借鉴：掌握度追踪与统计
  - 可借鉴：图片识题与草稿
  - 可借鉴：LLM_MOCK 离线兜底
- Lyceum：https://github.com/skwdng/Lyceum（Java 17 + Spring Boot 3.3 + Vue 3）
  - 可借鉴：评分口径可解释（分数/权重/命中依据/原话证据）
  - 可借鉴：AI 引用护栏与假引用拦截
  - 可借鉴：盲评表与人工标注回收脚本
  - 可借鉴：六维能力雷达
  - 可借鉴：单场 token 预算与模板兜底
- Labor-Law-AI-Advisory-System：https://github.com/0623som7/Labor-Law-AI-Advisory-System（FastAPI + 检索增强问答）
  - 可借鉴：法条/资料检索增强问答（RAG）
  - 可借鉴：回答附出处引用与来源溯源
  - 可借鉴：多轮会话与配置分档
  - 可借鉴：Docker Compose 部署
- genai-mindmap：https://github.com/c3502419401-chen/genai-mindmap（FastAPI + PostgreSQL + Vue 3 + @vue-flow）
  - 可借鉴：每个节点带 source_refs 引用角标、可点回原文并高亮
  - 可借鉴：节点引用覆盖率量化（69.6%–86%）
  - 可借鉴：三段式生成（骨架→结构→说明）
  - 可借鉴：思维导图/流程图/鱼骨图三种图型
  - 可借鉴：撤销栈 50 步与画布内建树
  - 可借鉴：个性化拆解方式与偏好记忆
