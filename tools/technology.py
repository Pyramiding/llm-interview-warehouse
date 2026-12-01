"""Validate and publish the team map, cases, JD skills, and reproducible projects."""
from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, defaultdict
from urllib.parse import urlencode

from preparation import RUN_LABELS, build_preparation_index, build_reproduction_index, load_runs
from recruiting import ROOT, SITE_URL, STATUS_LABELS, is_https

DIRECTIONS = {
    'search': '搜索与检索', 'ads': '广告', 'recsys': '推荐', 'rag': 'RAG 与知识库',
    'agents': '智能体与客服', 'infra': 'AI Infra', 'ml': '机器学习', 'risk': '风控',
    'vision': '视觉与多模态', 'speech': '语音与音频', 'foundation': '基础模型',
    'robotics': '机器人与自动驾驶', 'growth': '增长与营销',
}
TEAM_KINDS = {'team': '公开团队', 'lab': '研究实验室', 'project': '公开项目'}

MODULES = {
    'teams': ('公司与团队技术地图', 'team-map.md'),
    'cases': ('工业技术案例库', 'industrial-cases.md'),
    'skills': ('JD 技能图谱', 'jd-skills.md'),
    'labs': ('开源实战与复现', 'open-source-labs.md'),
    'repro': ('复现记录', 'reproduction.md'),
}

# The key used in recruiting and interview filters, followed by the people team's key.
COMPANY_KEYS = {
    '字节跳动': ('字节', 'bytedance-company'), '阿里巴巴': ('阿里', 'alibaba-company'),
    '腾讯': ('腾讯', 'tencent-company'), '百度': ('百度', 'baidu-company'),
    '蚂蚁集团': ('蚂蚁集团', 'ant-company'), '美团': ('美团', 'meituan-company'),
    '京东': ('京东', 'jd-company'), '快手': ('快手', 'kuaishou-company'),
    '小红书': ('小红书', 'rednote'), '滴滴': ('滴滴', 'didi'),
    '携程': ('携程', 'trip-travel-ai'), '携程集团': ('携程', 'trip-travel-ai'),
    '哔哩哔哩': ('哔哩哔哩', 'bilibili'), '网易': ('网易', 'netease-company'),
    '知乎': ('知乎', 'zhihu-recsys'), 'DeepSeek': ('DeepSeek', 'deepseek'),
    '月之暗面': ('月之暗面', 'kimi'), '智谱': ('智谱', 'glm'), 'MiniMax': ('MiniMax', 'minimax'),
    '华为': ('华为', 'huawei-company'), '小米': ('小米', 'xiaomi-company'),
    '商汤': ('商汤科技', 'sensetime'), '科大讯飞': ('科大讯飞', 'iflytek-company'),
    '智元机器人': ('智元机器人', 'agibot'), '宇树科技': ('宇树科技', 'unitree'),
    'Microsoft': ('微软', 'microsoft-global'), 'NVIDIA': ('NVIDIA', 'nvidia-global'),
    'Google': ('Google', 'google'), 'Meta': ('Meta', 'meta'), 'Amazon': ('Amazon', 'amazon'),
    'Apple': ('Apple', 'apple-global'), 'OpenAI': ('OpenAI', 'openai'),
    'Anthropic': ('Anthropic', 'anthropic'),
    'Hugging Face': ('Hugging Face', 'huggingface'),
}

# Match normalized JD fields. A skill is counted at most once per record.
SKILL_RULES = (
    ('python', 'Python', r'\bpython\b', '01-transformer-and-math.md'),
    ('cpp', 'C / C++', r'(?<![\w+])c\+\+(?!\+)|(?<!\w)c\s*语言', '08-inference-and-serving.md'),
    ('java', 'Java / Go', r'\bjava\b|\bgolang\b|go\s*语言', '08-inference-and-serving.md'),
    ('sql', 'SQL', r'\bsql\b|\bhive\b|\bclickhouse\b|\bpostgresql\b', '16-llm-search.md'),
    ('algorithm', '算法与数据结构', r'数据结构|算法基础', '01-transformer-and-math.md'),
    ('pytorch', 'PyTorch', r'\bpytorch\b', '03-sft-and-peft.md'),
    ('tensorflow', 'TensorFlow / JAX / 飞桨', r'\btensorflow\b|\bjax\b|\bpaddlepaddle\b|飞桨', '09-distributed-training.md'),
    ('pretraining', '预训练与数据工程', r'预训练|数据配比|语料清洗|\bpre[- ]?training\b|scaling\s+law', '02-pretraining-and-data.md'),
    ('transformer', 'Transformer 与 MoE', r'\btransformer\b|\bmoe\b|混合专家|稀疏专家', '05-architectures-moe-long-context.md'),
    ('finetuning', 'SFT / LoRA / PEFT', r'\bsft\b|\bq?lora\b|\bpeft\b|指令微调|参数高效微调', '03-sft-and-peft.md'),
    ('alignment', '后训练与偏好对齐', r'后训练|强化学习对齐|\brlhf\b|\bgrpo\b|\brlvr\b|\bdpo\b|\bppo\b|\bverl\b', '04-alignment-and-rl.md'),
    ('distributed', '分布式训练', r'分布式训练|并行训练|\bmegatron\b|\bdeepspeed\b|\bfsdp\b|\bzero\b|张量并行', '09-distributed-training.md'),
    ('cuda', 'CUDA / Triton / GPU 算子', r'\bcuda\b|\btriton\b|\bcutlass\b|\bgpu\s*算子|\bkernels?\b|算子优化', '08-inference-and-serving.md'),
    ('serving', '模型推理与在线服务', r'推理优化|推理加速|模型部署|推理框架|推理服务|\bvllm\b|\bsglang\b|tensorrt|\bllama\.cpp\b', '08-inference-and-serving.md'),
    ('compression', '量化、压缩与蒸馏', r'量化|蒸馏|模型压缩|\b(?:awq|gptq|quantization)\b', '10-compression-and-distillation.md'),
    ('rag', 'RAG 与混合检索', r'\brag\b|检索增强|混合召回|向量检索|向量数据库|\b(?:faiss|milvus|pgvector)\b', '06-rag-and-retrieval.md'),
    ('agent', 'Agent 与工具调用', r'\bagents?\b|智能体|工具调用|\bfunction\s+calling\b|\bmcp\b|\blanggraph\b', '07-agents-and-tool-use.md'),
    ('evaluation', '模型评测与安全', r'模型评测|评测体系|\bbenchmark\b|模型安全|幻觉评估|\bllm[- ]as[- ]a[- ]judge\b', '13-evaluation-and-safety.md'),
    ('reasoning', '推理能力与测试时计算', r'推理能力|测试时计算|推理链|思维链|\btest[- ]time\s+(?:compute|scaling)\b|\bchain.of.thought\b', '11-reasoning-and-test-time-compute.md'),
    ('multimodal', '多模态模型', r'多模态|视觉语言|\b(?:multimodal|vlm|mllm|clip|llava)\b', '12-multimodal.md'),
    ('vision', '计算机视觉', r'计算机视觉|目标检测|图像分割|图像生成|\byolo\b|\bopencv\b|\bocr\b', '12-multimodal.md'),
    ('speech', '语音识别与合成', r'语音识别|语音合成|音色克隆|\b(?:asr|tts|whisper|rnnt)\b', '22-llm-speech.md'),
    ('search', '搜索召回与排序', r'搜索排序|搜索召回|学习排序|信息检索|\b(?:bm25|elasticsearch|opensearch|rerank\w*)\b', '16-llm-search.md'),
    ('recsys', '推荐系统', r'推荐系统|个性化推荐|推荐算法|生成式推荐|协同过滤|\b(?:recsys|recommender)\b', '18-llm-recommendation.md'),
    ('ads', '广告预估与竞价', r'计算广告|广告排序|广告预估|点击率预估|转化率预估|\b(?:ctr|cvr|ocpx)\b|广告竞价', '17-llm-ads.md'),
    ('growth', '增长与因果推断', r'用户增长|因果推断|\buplift\b|增长实验|增量营销|\bcausal\s+inference\b', '19-llm-growth.md'),
    ('risk', '风控与反欺诈', r'风控|反欺诈|反作弊|反洗钱|\bfraud\b', '21-llm-risk.md'),
    ('experiments', 'A/B 实验与实验分析', r'\ba\s*[/／]\s*b\s*(?:实验|测试|test\w*)?|随机对照实验|在线实验', '19-llm-growth.md'),
    ('data', '大数据与流式计算', r'\b(?:spark|flink|kafka|hadoop|beam)\b|流式计算|数据仓库', '02-pretraining-and-data.md'),
    ('robotics', '具身智能与机器人', r'具身智能|机器人学习|机器人控制|\b(?:robotics|ros2|vla)\b', '14-code-and-embodied-models.md'),
    ('nlp', 'NLP 与语言理解', r'自然语言处理|文本理解|机器翻译|信息抽取|\bnlp\b', '15-domain-models-and-research.md'),
    ('service', '客服与对话系统', r'智能客服|客服机器人|对话系统|对话管理|智能坐席', '23-llm-service.md'),
    ('optimization', '优化算法与数值优化', r'优化算法|数值优化|凸优化|梯度下降', '01-transformer-and-math.md'),
    ('optimizers', '优化器与学习率调度', r'优化器|学习率调度|\badamw\b|\bsgd\b', '01-transformer-and-math.md'),
    ('seq-modeling', '序列建模', r'序列建模|时序序列建模|sequence modeling', '01-transformer-and-math.md'),
    ('machine-learning', '机器学习', r'机器学习|\bmachine learning\b', '01-transformer-and-math.md'),
    ('deep-learning', '深度学习', r'深度学习|\bdeep learning\b', '01-transformer-and-math.md'),
    ('data-cleaning', '语料清洗与去重', r'数据清洗|语料清洗|文本去重|近似去重', '02-pretraining-and-data.md'),
    ('data-quality', '数据质量与筛选', r'数据质量|质量筛选|数据筛选|数据过滤', '02-pretraining-and-data.md'),
    ('corpus-curation', '语料构建与数据配比', r'语料构建|语料库构建|数据配比|语料配比', '02-pretraining-and-data.md'),
    ('synthetic-data', '合成数据', r'合成数据|数据合成|合成语料|synthetic data', '02-pretraining-and-data.md'),
    ('scaling-law', 'Scaling Law 与训练配方', r'\bscaling laws?\b|缩放定律|训练配方', '02-pretraining-and-data.md'),
    ('continued-pretrain', '继续预训练', r'继续预训练|持续预训练|continual pre[- ]?training', '02-pretraining-and-data.md'),
    ('data-spark', 'Spark', r'\bspark\b|\bpyspark\b', '02-pretraining-and-data.md'),
    ('data-flink', 'Flink', r'\bflink\b', '02-pretraining-and-data.md'),
    ('torch-training', '训练框架开发', r'训练框架|训练引擎|trainer 框架|training infrastructure', '03-sft-and-peft.md'),
    ('sft-supervision', 'SFT 与指令数据', r'\bsft\b|指令微调|监督微调|指令数据|instruction tuning', '03-sft-and-peft.md'),
    ('lora-adapters', 'LoRA / QLoRA', r'\bq?lora\b|低秩适配', '03-sft-and-peft.md'),
    ('generic-finetune', '领域微调与模型适配', r'领域微调|模型微调|模型适配|fine[- ]?tun(?:e|ing)', '03-sft-and-peft.md'),
    ('reinforcement-learning', '强化学习', r'强化学习|\breinforcement learning\b', '04-alignment-and-rl.md'),
    ('rlhf-pipeline', 'RLHF', r'\brlhf\b|人类反馈强化学习', '04-alignment-and-rl.md'),
    ('reward-model', '奖励模型与奖励设计', r'奖励模型|奖励设计|reward model|reward design', '04-alignment-and-rl.md'),
    ('dpo-preference', 'DPO 与直接偏好优化', r'\bdpo\b|直接偏好优化', '04-alignment-and-rl.md'),
    ('ppo-optimization', 'PPO 与近端策略优化', r'\bppo\b|近端策略优化', '04-alignment-and-rl.md'),
    ('grpo-optimization', 'GRPO 与组相对策略优化', r'\bgrpo\b|组相对策略优化', '04-alignment-and-rl.md'),
    ('rlvr-verifiable', 'RLVR 与可验证奖励', r'\brlvr\b|可验证奖励', '04-alignment-and-rl.md'),
    ('alignment-training', '模型对齐', r'模型对齐|AI 对齐|偏好对齐|大模型对齐', '04-alignment-and-rl.md'),
    ('verl-training', 'verl 与强化学习训练系统', r'\bverl\b', '04-alignment-and-rl.md'),
    ('agent-rl', 'Agent RL / 智能体强化学习', r'agent\s*rl|智能体强化学习|agent.{0,12}强化学习', '04-alignment-and-rl.md'),
    ('moe-routing', 'MoE 与专家路由', r'\bmoe\b|混合专家|稀疏专家|专家路由', '05-architectures-moe-long-context.md'),
    ('long-context', '长上下文建模', r'长上下文|超长上下文|长序列建模|\blong[- ]context\b', '05-architectures-moe-long-context.md'),
    ('sparse-attention', '稀疏注意力', r'稀疏注意力|sparse attention', '05-architectures-moe-long-context.md'),
    ('knowledge-base', '知识库与知识工程', r'知识库|知识工程|knowledge base', '06-rag-and-retrieval.md'),
    ('rag-qa', 'RAG 与检索增强生成', r'\brag\b|检索增强生成|retrieval[- ]augmented generation', '06-rag-and-retrieval.md'),
    ('vector-index', '向量检索与向量数据库', r'向量检索|向量数据库|向量索引|\b(?:milvus|faiss|pgvector|vector database)\b', '06-rag-and-retrieval.md'),
    ('retrieval-embeddings', 'Embedding 与向量表征', r'\bembeddings?\b|向量表征|向量表示|稠密表征', '06-rag-and-retrieval.md'),
    ('knowledge-graph', '知识图谱与图检索', r'知识图谱|\bknowledge graph\b|\bgraphrag\b', '06-rag-and-retrieval.md'),
    ('tool-use', '工具调用与函数调用', r'工具调用|函数调用|function calling|tool.calling', '07-agents-and-tool-use.md'),
    ('mcp-protocol', 'MCP', r'\bmcp\b|模型上下文协议|model context protocol', '07-agents-and-tool-use.md'),
    ('agent-workflow', 'Agent 工作流', r'智能体工作流|智能体编排|agent\s*工作流|agent\s*workflow|多步工作流|工作流编排', '07-agents-and-tool-use.md'),
    ('multi-agent', '多智能体协作', r'多智能体|multi[- ]agent|智能体协作', '07-agents-and-tool-use.md'),
    ('task-planning', '任务规划与分解', r'任务规划|任务分解|规划分解|task planning|task decomposition', '07-agents-and-tool-use.md'),
    ('context-management', '上下文管理', r'上下文管理|上下文工程|context management|context engineering', '07-agents-and-tool-use.md'),
    ('agent-memory', '长期记忆', r'长期记忆|分层记忆|long[- ]term memory', '07-agents-and-tool-use.md'),
    ('agent-runtime', 'Agent 运行时与 Harness', r'agent.{0,8}运行时|agent\s*harness|智能体运行时', '07-agents-and-tool-use.md'),
    ('kv-cache', 'KV Cache', r'\bkv[-_ ]*cache\b|kv\s*缓存', '08-inference-and-serving.md'),
    ('speculative-decoding', '投机解码', r'投机解码|推测解码|speculative decoding', '08-inference-and-serving.md'),
    ('vllm-serving', 'vLLM', r'\bvllm\b', '08-inference-and-serving.md'),
    ('sglang-serving', 'SGLang', r'\bsglang\b', '08-inference-and-serving.md'),
    ('tensorrt-serving', 'TensorRT / TensorRT-LLM', r'\btensorrt\b', '08-inference-and-serving.md'),
    ('cuda-programming', 'CUDA', r'\bcuda\b', '08-inference-and-serving.md'),
    ('triton-kernels', 'Triton', r'\btriton\b', '08-inference-and-serving.md'),
    ('compiler-optimization', '编译器与图优化', r'编译优化|图编译|计算图优化|编译器优化|\bxla\b', '08-inference-and-serving.md'),
    ('memory-performance', '显存与内存优化', r'显存优化|显存管理|内存优化|内存管理|显存利用', '08-inference-and-serving.md'),
    ('megatron-lm', 'Megatron-LM', r'\bmegatron\b', '09-distributed-training.md'),
    ('deepspeed-zero', 'DeepSpeed / ZeRO', r'\bdeepspeed\b|\bzero[- ]?[123]\b', '09-distributed-training.md'),
    ('fsdp-sharding', 'FSDP', r'\bfsdp2?\b|fully sharded data parallel', '09-distributed-training.md'),
    ('train-parallel', '训练并行策略', r'训练并行|数据并行|张量并行|流水线并行|专家并行|序列并行', '09-distributed-training.md'),
    ('nccl-collective', 'NCCL 与集合通信', r'\bnccl\b|集合通信|并行通信|\ball[- ]reduce\b', '09-distributed-training.md'),
    ('rdma-network', 'RDMA / InfiniBand', r'\brdma\b|\binfiniband\b|\broce\b', '09-distributed-training.md'),
    ('gpu-platform', 'GPU 集群与调度', r'gpu\s*(?:集群|调度|资源池)|gpu cluster|gpu scheduling', '09-distributed-training.md'),
    ('kubernetes', 'Kubernetes / K8s', r'\bkubernetes\b|\bk8s\b', '09-distributed-training.md'),
    ('ray-framework', 'Ray', r'\bray\b', '09-distributed-training.md'),
    ('distributed-storage', '分布式系统与存储', r'分布式系统|分布式存储|distributed systems?', '09-distributed-training.md'),
    ('fault-tolerant-training', '训练容错与断点恢复', r'训练容错|断点恢复|故障恢复|容错机制|fault[- ]toleran(?:t|ce)', '09-distributed-training.md'),
    ('fp8-training', 'FP8 低精度计算', r'\bfp8\b|\be4m3\b|\be5m2\b', '10-compression-and-distillation.md'),
    ('distillation', '知识蒸馏', r'知识蒸馏|模型蒸馏|knowledge distillation', '10-compression-and-distillation.md'),
    ('quantization', '模型量化', r'模型量化|量化算法|\bawq\b|\bgptq\b|\bquantization\b', '10-compression-and-distillation.md'),
    ('vlm', '视觉语言模型', r'视觉语言模型|视觉语言理解|图文理解|\bvlm\b|\bmllm\b', '12-multimodal.md'),
    ('diffusion', '扩散模型', r'扩散模型|\bdiffusion models?\b|\bdit\b|\bldm\b', '12-multimodal.md'),
    ('image-generation', '图像生成与编辑', r'图像生成|图像编辑|文生图|图生图|image generation', '12-multimodal.md'),
    ('video-generation', '视频生成', r'视频生成|文生视频|图生视频|video generation', '12-multimodal.md'),
    ('video-understanding', '视频理解', r'视频理解|视频内容理解|video understanding', '12-multimodal.md'),
    ('ocr-recognition', 'OCR 与文档识别', r'\bocr\b|光学字符识别|文档解析|票据识别', '12-multimodal.md'),
    ('object-detection', '目标检测', r'目标检测|object detection|\byolo\b', '12-multimodal.md'),
    ('reconstruction-3d', '三维重建', r'3d\s*重建|三维重建|3d reconstruction|\bnerf\b', '12-multimodal.md'),
    ('auto-evaluation', '自动化评测', r'自动化评测|自动评测|评测自动化|llm[- ]as[- ]a[- ]judge', '13-evaluation-and-safety.md'),
    ('agent-evaluation', 'Agent 评测与轨迹评测', r'agent\s*(?:评测|评估|evaluation)|智能体评测|轨迹评估', '13-evaluation-and-safety.md'),
    ('model-safety', '模型安全与红队', r'模型安全|红队评测|模型红队|model safety|red teaming', '13-evaluation-and-safety.md'),
    ('evaluation-regression', '回归测试与基准维护', r'回归测试|评测回归|基准维护|regression testing', '13-evaluation-and-safety.md'),
    ('code-generation', '代码生成', r'代码生成|编程模型|code generation', '14-code-and-embodied-models.md'),
    ('world-model', '世界模型', r'世界模型|world models?', '14-code-and-embodied-models.md'),
    ('vla-robotics', 'VLA / 视觉语言动作模型', r'\bvla\b|视觉语言动作模型|vision[- ]language[- ]action', '14-code-and-embodied-models.md'),
    ('robot-policy', '机器人动作策略', r'动作策略|运动控制|机器人学习|机器人抓取|模仿学习', '14-code-and-embodied-models.md'),
    ('data-mining', '数据挖掘', r'数据挖掘|data mining', '15-domain-models-and-research.md'),
    ('graph-learning', '图学习与图神经网络', r'图学习|图神经网络|\bgnn\b|graph neural networks?', '15-domain-models-and-research.md'),
    ('nlp-understanding', '自然语言理解', r'Natural language understanding|自然语言理解|\bnlu\b|语义理解', '15-domain-models-and-research.md'),
    ('time-series', '时序预测与建模', r'时序建模|时序预测|时间序列|供需预测|time series', '15-domain-models-and-research.md'),
    ('query-understanding', '查询理解与改写', r'查询理解|查询改写|query understanding|query rewriting|搜索意图', '16-llm-search.md'),
    ('search-relevance', '搜索相关性', r'搜索相关性|检索相关性|search relevance', '16-llm-search.md'),
    ('learning-to-rank', '学习排序与重排', r'学习排序|learning to rank|\bltr\b|重排序|重排|\brerank\w*\b', '16-llm-search.md'),
    ('generative-retrieval', '生成式检索', r'生成式检索|生成式召回|generative retrieval', '16-llm-search.md'),
    ('ctr-cvr', 'CTR / CVR 预估', r'\bctr\b|\bcvr\b|点击率预估|转化率预估', '17-llm-ads.md'),
    ('ad-auction', '广告竞价与出价', r'广告竞价|广告出价|智能出价|\bocpx\b|real.time bidding', '17-llm-ads.md'),
    ('ad-creatives', '广告创意与素材', r'广告创意|广告素材|创意生成|广告投放', '17-llm-ads.md'),
    ('rec-ranking', '推荐排序', r'推荐排序|推荐精排|推荐粗排|推荐重排|ranking for recommendation', '18-llm-recommendation.md'),
    ('multitask-ranking', '多任务与多目标排序', r'多目标排序|多任务排序|多目标学习|\bmmoe\b', '18-llm-recommendation.md'),
    ('generative-rec', '生成式推荐', r'生成式推荐|generative recommendation', '18-llm-recommendation.md'),
    ('user-modeling', '用户画像与兴趣建模', r'用户建模|用户画像|兴趣建模|用户表征|user modeling', '18-llm-recommendation.md'),
    ('cold-start', '冷启动', r'冷启动|cold[- ]start', '18-llm-recommendation.md'),
    ('uplift', 'Uplift 与增量建模', r'\buplift\b|增量建模|增量归因|增量营销', '19-llm-growth.md'),
    ('user-feedback', '用户反馈与行为分析', r'用户反馈|行为分析|user feedback|behavioral analysis', '19-llm-growth.md'),
    ('operations-research', '运筹优化与资源分配', r'运筹优化|运筹学|资源分配|operations research', '19-llm-growth.md'),
    ('pricing', '动态定价', r'动态定价|定价算法|dynamic pricing', '20-llm-marketing.md'),
    ('marketing-analytics', '营销策略与效果评估', r'营销策略|营销分析|营销效果|marketing analytics', '20-llm-marketing.md'),
    ('fraud-detection', '反欺诈与风险识别', r'反欺诈|风险识别|交易风控|fraud detection', '21-llm-risk.md'),
    ('content-moderation', '内容审核与内容安全', r'内容审核|内容安全|内容治理|content moderation', '21-llm-risk.md'),
    ('privacy-ml', '隐私保护与联邦学习', r'隐私保护|联邦学习|差分隐私|federated learning|differential privacy', '21-llm-risk.md'),
    ('asr', 'ASR 与语音转写', r'\basr\b|语音识别|语音转写|自动语音识别', '22-llm-speech.md'),
    ('tts', 'TTS 与语音生成', r'\btts\b|语音合成|语音生成|text[- ]to[- ]speech', '22-llm-speech.md'),
    ('realtime-speech', '实时语音交互', r'语音交互|语音大模型|语音对话|实时语音', '22-llm-speech.md'),
    ('multi-turn-dialogue', '多轮对话与对话管理', r'多轮对话|对话管理|multi[- ]turn dialogue', '23-llm-service.md'),
    ('customer-support', '智能客服与坐席辅助', r'智能客服|客服机器人|智能坐席|坐席辅助|客服', '23-llm-service.md'),
)
# ASCII boundaries keep English skill names matchable next to Chinese text.
MATCHERS = [(key, re.compile(pattern, re.I | re.ASCII)) for key, _, pattern, _ in SKILL_RULES]


def tech_url(module, **filters):
    return f'{SITE_URL}technology.html?{urlencode(dict(module=module, **filters))}'


def require_text(record, *fields):
    for field in fields:
        assert isinstance(record.get(field), str) and record[field].strip(), (record.get('id'), field)


def load_technology():
    data = json.loads((ROOT / 'data/technology.json').read_text())
    ids, team_names = set(), set()
    teams = {row['id'] for row in data['teams']}
    assert len(teams) >= 100, 'The team map needs at least 100 sourced entries'
    assert len(data['cases']) >= 100 and len(data['labs']) >= 100, 'Cases and labs each need at least 100 entries'
    for section in ('teams', 'cases', 'labs'):
        for row in data[section]:
            key = row['id']
            assert re.fullmatch(r'[a-z][a-z0-9]*(-[a-z0-9]+)*', key) and key not in ids, key
            ids.add(key)
            assert row['refs'] and len({ref['url'] for ref in row['refs']}) == len(row['refs']), key
            for ref in row['refs']:
                require_text(ref, 'title', 'url')
                assert is_https(ref['url']), (key, ref['url'])
            require_text(row, 'summary')
            if section == 'teams':
                require_text(row, 'name', 'company', 'direction', 'kind')
                pair = row['company'], row['name']
                assert row['direction'] in DIRECTIONS and row['kind'] in TEAM_KINDS and pair not in team_names, key
                team_names.add(pair)
            else:
                require_text(row, 'title', 'team')
                assert row['team'] in teams, key
                if section == 'cases':
                    require_text(row, 'design', 'measurement', 'constraint')
                else:
                    require_text(row, 'environment', 'check', 'tradeoff')
                    assert len(row['steps']) >= 2 and all(isinstance(step, str) and step.strip() for step in row['steps']), key
    return data


def job_signals(recruiting):
    sample = []
    for source in recruiting['jobs']:
        fields = ('skills', 'responsibilities', 'requirements', 'preferred')
        evidence = ' '.join([source['title'], *(text for key in fields for text in source.get(key, []))])
        evidence = unicodedata.normalize('NFKC', evidence)
        matched = [key for key, regex in MATCHERS if regex.search(evidence)]
        sample.append(dict(id=source['id'], title=source['title'], company=source['company_key'],
                           type=source['job_type'], direction=source['direction'],
                           status=source['job_status'], skills=matched))
    return sample


def technology_catalog(recruiting, people_teams, interview_companies):
    data = load_technology()
    job_companies = {job['company_key'] for job in recruiting['jobs']}
    links = {}
    for company in sorted({team['company'] for team in data['teams']}):
        company_key, people_key = COMPANY_KEYS.get(company, (company, ''))
        matches = []
        if company_key in job_companies:
            matches.append(dict(label='同公司 JD', view='jobs', company=company_key))
        if company_key in interview_companies:
            matches.append(dict(label='同公司面经', view='interviews', company=company_key))
        if people_key in people_teams:
            matches.append(dict(label='同公司人物', view='people', people_team=people_key))
        links[company] = matches
    return dict(
        data, directions=DIRECTIONS, kinds=TEAM_KINDS, modules={key: title for key, (title, _) in MODULES.items()},
        company_links=links, jobs=job_signals(recruiting), job_directions=recruiting['directions'],
        runs=load_runs(data['labs']), run_labels=RUN_LABELS,
        job_companies={job['company_key']: job['company'] for job in recruiting['jobs']},
        job_statuses=STATUS_LABELS, jd_checked=max(job['accessed'] for job in recruiting['jobs']),
        skills=[dict(id=key, label=label, practice=f'docs/topics/{practice}') for key, label, _, practice in SKILL_RULES],
    )


def source_links(row):
    return ' · '.join(f'[{ref["title"]}]({ref["url"]})' for ref in row['refs'])


def directions_index(rows, teams):
    grouped = defaultdict(list)
    for row in rows:
        grouped[teams[row['team']]['direction']].append(row)
    ordered = [(key, grouped[key]) for key in DIRECTIONS if grouped[key]]
    links = [f'[{DIRECTIONS[key]}（{len(items)}）](#direction-{key})' for key, items in ordered]
    return ['## 按方向', '', ' · '.join(links), ''], ordered


def build_technology_indexes(recruiting, topics):
    data = load_technology()
    build_preparation_index(recruiting, topics, data)
    history = load_runs(data['labs'])
    build_reproduction_index(data['labs'], history)
    teams = {row['id']: row for row in data['teams']}
    groups = defaultdict(list)
    for row in data['teams']:
        groups[row['company']].append(row)
    nav = ' · '.join(f'[{label}]({file})' for label, file in MODULES.values())
    out = ROOT / 'docs/technology'
    out.mkdir(exist_ok=True)

    def title(module, text):
        name, _ = MODULES[module]
        return [f'# {name}', '', f'[打开网页版]({tech_url(module)}) · [返回仓库首页](../../README.md)', '', nav, '', text, '']

    lines = title('teams', f'共 {len(teams)} 条，覆盖 {len(groups)} 家公司和机构。每条标注公开团队、研究实验室或公开项目。点击每条出处可核对技术方向。网页版还能跳到站内同公司的岗位、面经和人物。')
    anchors = {company: rows[0]['id'] for company, rows in groups.items()}
    lines.extend([' · '.join(f'[{company}](#{anchors[company]})' for company in groups), ''])
    case_refs = defaultdict(list)
    lab_refs = defaultdict(list)
    for rows, refs in ((data['cases'], case_refs), (data['labs'], lab_refs)):
        for row in rows:
            refs[row['team']].append(row)
    for company, rows in groups.items():
        lines.extend([f'## {company}', ''])
        for row in rows:
            key = row['id']
            links = [source_links(row)]
            links.extend(f'[{item["title"]}](industrial-cases.md#{item["id"]})' for item in case_refs[key])
            links.extend(f'[{item["title"]}](open-source-labs.md#{item["id"]})' for item in lab_refs[key])
            lines.extend([f'<a id="{key}"></a>', '', f'### {row["name"]}', '',
                          f'{TEAM_KINDS[row["kind"]]} · {DIRECTIONS[row["direction"]]}', '', row['summary'], '',
                          ' · '.join(links), ''])
    (out / MODULES['teams'][1]).write_text('\n'.join(lines).rstrip() + '\n')

    cases = data['cases']
    lines = title('cases', f'共 {len(cases)} 个案例，按公开论文、技术报告和工程文章整理。每个案例记录设计、评价方式与落地约束。公开数值沿用来源中的模型、数据和实验口径。')
    index, grouped = directions_index(cases, teams)
    lines.extend(index)
    for direction, entries in grouped:
        lines.extend([f'<a id="direction-{direction}"></a>', '', f'## {DIRECTIONS[direction]}', ''])
        for row in entries:
            team = teams[row['team']]
            lines.extend([f'<a id="{row["id"]}"></a>', '', f'### {row["title"]}', '',
                          f'[{team["company"]} · {team["name"]}](team-map.md#{team["id"]})', '',
                          row['summary'], '', f'- **方案** · {row["design"]}',
                          f'- **评价** · {row["measurement"]}', f'- **落地约束** · {row["constraint"]}', '',
                          source_links(row), ''])
    (out / MODULES['cases'][1]).write_text('\n'.join(lines).rstrip() + '\n')

    labs = data['labs']
    lines = title('labs', f'共 {len(labs)} 个实验。按公开仓库或官方教程跑最小实验，记录依赖、版本及可检查的输出。')
    index, grouped = directions_index(labs, teams)
    lines.extend(index)
    for direction, entries in grouped:
        lines.extend([f'<a id="direction-{direction}"></a>', '', f'## {DIRECTIONS[direction]}', ''])
        for row in entries:
            team = teams[row['team']]
            lines.extend([f'<a id="{row["id"]}"></a>', '', f'### {row["title"]}', '',
                          f'[{team["company"]} · {team["name"]}](team-map.md#{team["id"]})', '', row['summary'], '',
                          f'**环境** · {row["environment"]}', ''])
            lines.extend(f'{i}. {step}' for i, step in enumerate(row['steps'], 1))
            lines.extend(['', f'**验收** · {row["check"]}', '', f'**技术取舍** · {row["tradeoff"]}', '', source_links(row), ''])
            if row['id'] in history:
                lines.extend([f'[查看运行记录](reproduction.md#{row["id"]})', ''])
    (out / MODULES['labs'][1]).write_text('\n'.join(lines).rstrip() + '\n')

    jobs = job_signals(recruiting)
    lines = title('skills', f'从仓库 {len(jobs)} 条 JD 记录提取 {len(SKILL_RULES)} 组技能的提及，涵盖标题、职责、要求、优先项和已标注技能。每个技能在同一条记录中只计一次。一条 JD 可能同时命中方向总类与细分技能，例如分布式训练与 FSDP。历史、待确认及可投入口记录均有保留，网页版可按状态筛选。')
    for category in ('全部', '校招', '社招', '实习'):
        selected = [job for job in jobs if category == '全部' or job['type'] == category]
        counts = Counter(skill for job in selected for skill in job['skills'])
        rows = sorted(SKILL_RULES, key=lambda row: (-counts[row[0]], row[1]))
        lines.extend([f'## {category}（{len(selected)} 条 JD）', '',
                      '| 技能 | 提及条数 | 占该组 JD | 练习入口 |', '|---|---:|---:|---|'])
        for key, label, _, path in rows:
            percent = counts[key] / len(selected) if selected else 0
            lines.append(f'| {label} | {counts[key]} | {percent:.1%} | [相关专题](../topics/{path}) |')
        lines.append('')
    (out / MODULES['skills'][1]).write_text('\n'.join(lines).rstrip() + '\n')
