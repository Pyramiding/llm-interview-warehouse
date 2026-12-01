"""Validate and publish the team map, cases, JD skills, and reproducible projects."""
from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter, defaultdict
from urllib.parse import urlencode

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
    assert data['cases'] and data['labs']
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
        job_companies={job['company_key']: job['company'] for job in recruiting['jobs']},
        job_statuses=STATUS_LABELS, jd_checked=max(job['accessed'] for job in recruiting['jobs']),
        skills=[dict(id=key, label=label, practice=f'docs/topics/{practice}') for key, label, _, practice in SKILL_RULES],
    )


def source_links(row):
    return ' · '.join(f'[{ref["title"]}]({ref["url"]})' for ref in row['refs'])


def build_technology_indexes(recruiting):
    data = load_technology()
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

    lines = title('cases', '按公开论文、技术报告和工程文章整理。每个案例记录设计、评价方式与落地约束。公开数值沿用来源中的模型、数据和实验口径。')
    for row in data['cases']:
        team = teams[row['team']]
        lines.extend([f'<a id="{row["id"]}"></a>', '', f'## {row["title"]}', '',
                      f'[{team["company"]} · {team["name"]}](team-map.md#{team["id"]}) · {DIRECTIONS[team["direction"]]}', '',
                      row['summary'], '', f'- **方案** · {row["design"]}',
                      f'- **评价** · {row["measurement"]}', f'- **落地约束** · {row["constraint"]}', '',
                      source_links(row), ''])
    (out / MODULES['cases'][1]).write_text('\n'.join(lines).rstrip() + '\n')

    lines = title('labs', '按公开仓库或官方教程跑最小实验。记录依赖与版本，把可检查的输出和技术取舍列入复盘。')
    for row in data['labs']:
        team = teams[row['team']]
        lines.extend([f'<a id="{row["id"]}"></a>', '', f'## {row["title"]}', '',
                      f'[{team["company"]} · {team["name"]}](team-map.md#{team["id"]})', '', row['summary'], '',
                      f'**环境** · {row["environment"]}', ''])
        lines.extend(f'{i}. {step}' for i, step in enumerate(row['steps'], 1))
        lines.extend(['', f'**验收** · {row["check"]}', '', f'**技术取舍** · {row["tradeoff"]}', '', source_links(row), ''])
    (out / MODULES['labs'][1]).write_text('\n'.join(lines).rstrip() + '\n')

    jobs = job_signals(recruiting)
    lines = title('skills', f'从仓库 {len(jobs)} 条 JD 记录提取技能提及，涵盖标题、职责、要求、优先项和已标注技能。每个技能在同一条记录中只计一次。一条 JD 可能提及多个技能。历史、待确认及可投入口记录均有保留，网页版可按状态筛选。')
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
