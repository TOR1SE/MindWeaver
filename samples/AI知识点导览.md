# AI 知识点导览（含参考链接）

## 大模型与提示工程
涉及技术：提示设计、上下文组织、少样本示例、结构化输出、推理提示。参考场景：知识问答、内容创作、信息抽取与格式转换。
### 提示工程与上下文组织（K01，难度 1）
用清晰的任务说明、角色设定、示例与输出格式约束，把上下文组织成模型容易遵循的结构；上下文长度有限，重要信息前置、冗余信息裁剪是稳定输出的前提。
关键技术：系统提示、少样本示例、上下文裁剪、输出格式约束。
关联知识点：K02、K03。
- 参考链接：Prompt engineering - OpenAI API https://platform.openai.com/docs/guides/prompt-engineering
- 参考链接：Anthropic Prompt Engineering Overview https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview

### 思维链与推理提示（K02，难度 2）
让模型显式给出中间推理步骤，可显著提升多步推理与规划任务的正确率；ReAct 进一步把推理与行动交替组织，是智能体循环的基础范式。
关键技术：Chain-of-Thought、ReAct、分步求解、自洽性采样。
前置知识点：K01。
关联知识点：K07。
- 参考链接：Chain-of-Thought Prompting Elicits Reasoning in Large Language Models https://arxiv.org/abs/2201.11903
- 参考链接：ReAct: Synergizing Reasoning and Acting in Language Models https://arxiv.org/abs/2210.03629

### 结构化输出与函数调用（K03，难度 2）
通过 JSON Schema、工具定义等方式约束模型按固定结构返回，便于程序解析与校验；解析失败时做容错修复（去围栏、补引号、截取首尾花括号）。
关键技术：JSON Schema、函数调用、容错解析、输出校验。
前置知识点：K01。
关联知识点：K07。
- 参考链接：Function calling - OpenAI API https://platform.openai.com/docs/guides/function-calling
- 参考链接：JSON Schema 规范 https://json-schema.org/

## 检索增强与知识管理
涉及技术：文档解析、文本切分、向量检索、重排序、引用溯源。参考场景：团队知识库、文档问答、研究资料整理。
### 文档解析与文本切分（K04，难度 2）
把 PDF、Word、网页等非结构化文件解析成带层级的文本，再按语义边界切块；块大小与重叠度直接影响检索召回质量和上下文利用效率。
关键技术：版式解析、标题层级识别、语义切块、重叠窗口。
关联知识点：K05。
- 参考链接：Unstructured 文档解析文档 https://docs.unstructured.io/
- 参考链接：LangChain Text Splitters https://python.langchain.com/docs/concepts/text_splitters/

### 向量检索与重排序（K05，难度 3）
把文本块编码为向量并建立索引做近似最近邻召回，再用交叉编码器重排序精排；混合检索（关键词 + 向量）在术语精确匹配场景通常更稳。
关键技术：文本嵌入、向量索引、混合检索、重排序。
前置知识点：K04。
关联知识点：K06。
- 参考链接：Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks https://arxiv.org/abs/2005.11401
- 参考链接：Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks https://arxiv.org/abs/1908.10084

### 引用溯源与可核验生成（K06，难度 3）
生成内容时同时给出可点击的原始出处，让读者能核验每一句结论；实现上要求引用必须逐字匹配原文片段或来自真实检索结果，不允许模型自造链接。
关键技术：原文片段核验、出处标注、链接去重、相关度打分。
前置知识点：K05。
关联知识点：K04。
- 参考链接：Enabling Large Language Models to Generate Text with Citations https://arxiv.org/abs/2305.14627
- 参考链接：Retrieval-Augmented Generation for Large Language Models: A Survey https://arxiv.org/abs/2312.10997

## 智能体与工具调用
涉及技术：工具调用、任务规划、上下文协议、记忆、多智能体协作。参考场景：个人助理、自动化流程、跨系统操作。
### 工具调用与智能体循环（K07，难度 2）
模型在「思考—调用工具—观察结果」的循环里逐步完成任务；工具描述、参数校验、失败重试与步数上限决定系统是否稳定可控。
关键技术：工具定义、参数校验、观察回填、步数预算。
前置知识点：K03。
关联知识点：K08、K09。
- 参考链接：Toolformer: Language Models Can Teach Themselves to Use Tools https://arxiv.org/abs/2302.04761
- 参考链接：OpenAI Tools Guide https://platform.openai.com/docs/guides/tools

### MCP 模型上下文协议（K08，难度 2）
用统一协议把数据源与工具以服务器形式暴露给模型客户端，客户端只实现一次协议即可接入多种外部能力；核心概念是资源、工具与提示模板。
关键技术：Resources、Tools、Prompts、stdio / HTTP 传输。
前置知识点：K07。
关联知识点：K09。
- 参考链接：Model Context Protocol 官方文档 https://modelcontextprotocol.io/
- 参考链接：MCP 规范仓库 https://github.com/modelcontextprotocol/modelcontextprotocol

### 多智能体协作与工作流编排（K09，难度 3）
把复杂任务拆给多个角色智能体或节点化工作流，靠消息传递、状态机或图结构协作；需要解决上下文共享、循环终止、成本控制与结果汇总。
关键技术：角色分工、状态机编排、消息传递、终止条件。
前置知识点：K07。
关联知识点：K08。
- 参考链接：AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation https://arxiv.org/abs/2308.08155
- 参考链接：LangGraph 文档 https://langchain-ai.github.io/langgraph/

## 软件工程与系统质量
涉及技术：需求建模、自动化测试、性能优化、可观测性、持续交付。参考场景：项目研发、质量保障、线上运维。
### 需求分析与用例建模（K10，难度 1）
从干系人目标出发识别角色与用例，用用例图、用户故事与验收标准描述系统边界；把模糊诉求转成可测试的条目前先统一术语与范围。
关键技术：用例图、用户故事、验收标准、领域术语表。
关联知识点：K11。
- 参考链接：UML Diagrams - Martin Fowler https://martinfowler.com/bliki/UmlDiagram.html
- 参考链接：Use cases - Martin Fowler https://martinfowler.com/bliki/UseCase.html

### 测试策略与自动化测试（K11，难度 2）
按测试金字塔分配单元测试、集成测试与端到端测试的投入；用真实断言覆盖核心路径，把回归验证交给持续集成，而不是依赖人工点验。
关键技术：测试金字塔、单元测试、端到端测试、持续集成。
前置知识点：K10。
关联知识点：K12。
- 参考链接：The Practical Test Pyramid - Martin Fowler https://martinfowler.com/articles/practical-test-pyramid.html
- 参考链接：pytest 官方文档 https://docs.pytest.org/

### 性能优化与可观测性（K12，难度 3）
先测量再优化：用日志、指标、链路追踪定位瓶颈，再针对热点做缓存、批处理或异步化；改动后要复测，避免把成本转移到别处。
关键技术：指标与日志、链路追踪、缓存、压测与基准。
前置知识点：K11。
关联知识点：K11。
- 参考链接：Google SRE Book https://sre.google/sre-book/table-of-contents/
- 参考链接：OpenTelemetry 文档 https://opentelemetry.io/docs/

