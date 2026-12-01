# 开源实战与复现

[打开网页版](https://pyramiding.github.io/llm-interview-warehouse/technology.html?module=labs) · [返回仓库首页](../../README.md)

[公司与团队技术地图](team-map.md) · [工业技术案例库](industrial-cases.md) · [JD 技能图谱](jd-skills.md) · [开源实战与复现](open-source-labs.md)

按公开仓库或官方教程跑最小实验。记录依赖与版本，把可检查的输出和技术取舍列入复盘。

<a id="commerce-lab-easyrec"></a>

## EasyRec 本地点击率样例

[阿里巴巴 · 阿里云 PAI EasyRec 推荐框架](team-map.md#commerce-ali-easyrec)

用官方本地教程的数据和模型配置完成一次从 CSV 到模型评估的闭环。

**环境** · 使用 Linux 容器隔离依赖。EasyRec 0.8.8 本地文档的演示组合为 Python 3.6.8 和 TensorFlow 1.12.0，分支、样例和配置按同一版本使用。

1. 从本地教程获取 Avazu CTR 示例的训练、测试 CSV 和配置，检查标签字段及各列顺序。
2. 把配置中的训练、测试和模型输出路径指向本地目录。按教程执行 python -m easy_rec.python.train_eval，并传入 --pipeline_config_path 指向该配置。
3. 记录固定测试集的 AUC、训练耗时和模型产物。固定划分和随机种子后，修改一项模型配置，再对照重跑一次。

**验收** · 评估日志包含测试集 AUC，输出目录有检查点，两次对照读取同一测试集。保留命令、依赖版本与运行日志。

**技术取舍** · 官方示例使用较早的 TensorFlow。较新环境可以采用其他受支持的实现，但比较时需保持同一数据和指标。

[EasyRec 本地教程](https://easyrec.readthedocs.io/en/latest/quick_start/local_tutorial.html) · [训练配置与入口](https://easyrec.readthedocs.io/en/latest/train.html)

<a id="commerce-lab-rocketqa"></a>

## RocketQA 小语料召回对照

[百度 · 百度 RocketQA 密集检索](team-map.md#commerce-baidu-rocketqa)

用公开预训练编码器，比较语义召回与 BM25 对同义替换和长尾问题的覆盖。

**环境** · 安装官方 README 支持的 Python 与 PaddlePaddle 2.x，在独立环境运行 RocketQA。CPU 模式用 use_cuda=False，首次运行需要下载模型。

1. 准备包含明确答案的 30 段英文文本、10 个问题及人工标注的相关段落，保存固定语料和标注。
2. 按官方 README 安装 RocketQA。使用公开的英文检索模型分别调用 encode_query 和 encode_para，计算内积并生成前五个候选。
3. 用同一语料运行 BM25。逐题记录两种方法前五条的排序与正文，将同义改写问题单独汇总。

**验收** · 两个方法都输出每个问题的前五条和 Recall@5。保留至少两题失败例和语言模型选择，以便复查。

**技术取舍** · 小语料精确打分适合检查基础正确性。大语料上线还要评估 ANN 索引、内存、更新频率和高并发时延。

[RocketQA 官方安装、模型与 API](https://github.com/PaddlePaddle/RocketQA) · [RocketQA 训练方法原论文](https://arxiv.org/abs/2010.08191)

<a id="commerce-lab-paddleocr"></a>

## PaddleOCR 文档预处理对照

[百度 · 百度飞桨 PaddleOCR](team-map.md#commerce-baidu-ocr)

用同一批普通、旋转和不平整的中文页验证预处理模块及端到端精度。

**环境** · PaddleOCR 3.x 与该版本文档指定的 PaddlePaddle。CPU 可以用于小样本，两组实验使用同一运行设备及模型。

1. 准备 12 张自己生成的页面截图，混入横竖版、旋转和轻微透视变形，转录参考文本。
2. 按官方快速开始运行 OCR 流水线，保存识别文本、检测框、模型配置与耗时。
3. 在相同图片上只变更文档方向分类或矫正开关中的一项，逐页比较字符错误率、空结果和端到端耗时。

**验收** · 普通页和变形页均有可对照结果，保存最差的三张图片和配置。分别报告每类页面的字符错误率。

**技术取舍** · 预处理往往能改善异常页面，但会增加每页开销，也可能误改正常输入。是否启用取决于输入分布。

[PaddleOCR 3.x 快速开始](https://www.paddleocr.ai/main/en/quick_start.html) · [PaddleOCR 官方仓库](https://github.com/PaddlePaddle/PaddleOCR)

<a id="commerce-lab-jdsearch"></a>

## JDsearch 个性化商品搜索对照

[京东 · JDsearch 个性化商品搜索数据集](team-map.md#commerce-jd-query)

对比一个文本召回基线和利用历史交互的简单重排，观察同词不同用户的候选变化。

**环境** · Python 虚拟环境与论文作者发布的数据。按 README 下载可用文件，完整训练以外可以选择固定小样本。

1. 按作者 README 检查商品、搜索查询和用户历史关联字段，并选取一个固定的查询样本。
2. 用商品文本建立 BM25 基线。对同一候选列表，用查询前已存在的用户行为构造重排分数，并保留拆分规则以复核泄漏。
3. 在同一测试查询上比较 Recall@10 与 NDCG@10，给出至少一个同样查询词因历史不同而返回不同排序的例子。

**验收** · 保留固定查询 ID、相关性标签口径、两种排序的结果和失败例。用户行为仅来自对应曝光之前。

**技术取舍** · 点击、购买等信号的可靠性和稀疏度不同。公开数据离线表现适合对照模型，不代表任何在线业务的转化变化。

[作者维护的数据和说明](https://github.com/rucliujn/JDsearch) · [SIGIR JDsearch 论文](https://arxiv.org/abs/2305.14810)

<a id="commerce-lab-scql"></a>

## SCQL 多方 SQL 小样例

[蚂蚁集团 · 隐语 SCQL 多方协作查询](team-map.md#commerce-ant-scql)

用两方合成数据验证聚合查询的结果与允许披露的范围。

**环境** · Docker 与 Docker Compose。选择同一 SCQL 发行标签的容器和开源演示，先运行教程中的示例数据。

1. 从官方发布页选择带 opencore-demo 的版本，按同一标签的教程启动演示并确认参与方与服务正常。
2. 在两方分别准备包含连接键的合成数据。使用教程的权限配置方法允许必要的连接和汇总，按配置的聚合阈值准备足够样本。
3. 执行双方连接后的计数与金额分组汇总。用同一批合成数据在本地执行等价 SQL，将允许返回的聚合结果逐组对照。

**验收** · 允许返回的聚合与明文基准一致。保留权限配置、查询文本和执行日志，并用一个未授权输出验证拒绝行为。

**技术取舍** · 多方执行需要通信并依赖策略配置，运行开销与各方数据规模和连接命中率相关。实验使用合成数据便于逐项核对。

[SCQL 官方项目和指南入口](https://github.com/secretflow/scql) · [SCQL 官方版本和开源演示](https://github.com/secretflow/scql/releases)

<a id="repro-kuairec-offline"></a>

## 用 KuaiRec 比较热门基线与随机召回

[快手 · KuaiRec 高覆盖推荐数据](team-map.md#kuaishou-kuairec)

在高覆盖用户—短视频测试数据上离线比较两个简单推荐基线。

**环境** · Python 3.11、pandas、NumPy，普通 CPU 即可。先读取部分 CSV 确认列和体积，完整实验建议使用 8 GB 或以上内存。

1. 从项目 README 下载 KuaiRec 2.0，解压后确认 data/big_matrix.csv 与 data/small_matrix.csv。保留数据版本并记录采样种子。
2. 读取 user_id、video_id、watch_ratio，以 big_matrix 统计视频交互次数，生成热门排序。用固定随机种子生成随机对照。
3. 在 small_matrix 中按用户评测。剔除与训练集重复的用户—视频对，固定候选范围。以 watch_ratio >= 1 为自定义观看阈值，计算 Recall@10 和 NDCG@10，并报告有效用户数及样本覆盖率。
4. 再次运行时固定随机种子，换一个观看阈值做敏感性对照。

**验收** · 输出两条基线的同口径 Recall@10、NDCG@10 和有效用户数。每个指标在 [0, 1] 内，重复运行得到相同结果。

**技术取舍** · 观看比例可大于 1，自定义阈值衡量的是播放比例。高覆盖矩阵便于对照，结果受候选范围和筛选规则影响。

[KuaiRec 下载入口、字段字典与基线说明](https://github.com/chongminggao/KuaiRec) · [KuaiRec 原论文](https://arxiv.org/abs/2202.10842)

<a id="repro-wemm-retrieval"></a>

## 用 WeMM-Embedding-2B 跑图文相似度检索

[腾讯 · WeMM-Embedding 多模态检索](team-map.md#tencent-wemm)

使用微信视觉的公开图文例子，编码一张图像和两段字幕，再比较相似度。

**环境** · Python、支持 BF16 的 NVIDIA GPU 与 PyTorch CUDA 环境。模型依赖使用官方示例的 transformers==5.2.0 和 qwen-vl-utils==0.0.14。

1. 克隆 https://github.com/Tencent/WeMM-Embedding 。按 README 安装依赖：pip install torch transformers==5.2.0 "qwen-vl-utils==0.0.14" 。
2. 按 README Quick Start 加载 tencent/WeMM-Embedding-2B，用官方公开的图像和文本示例运行 encode。记下所用模型版本。
3. 对图片向量和文本向量执行 L2 归一化并做向量点积。用同样流程换一个公开图片和两段自编描述复测。

**验收** · 官方例的图片向量形状为 (1, 2048)。检查每个向量有限且范数接近 1，输出两条相似度分数及排序。用自建带标签的小样本记录 Recall@K。

**技术取舍** · 高分仅表示向量相似。评测结果依赖题材、图片尺寸与预处理版本，替换模型尺寸时要重新计时再比较。

[WeMM-Embedding 官方运行与依赖说明](https://github.com/Tencent/WeMM-Embedding) · [WeMM-Embedding-2B 权重](https://huggingface.co/tencent/WeMM-Embedding-2B)

<a id="repro-indextts2-demo"></a>

## 运行 IndexTTS2 官方语音合成示例

[哔哩哔哩 · IndexTTS 语音合成](team-map.md#bilibili-indextts)

使用项目自带参考音频与自编中文短句，检查语音输出和情绪条件。

**环境** · 按官方仓库使用 Git LFS、uv 与 NVIDIA GPU 环境，保留充足磁盘下载公开模型权重。先通过 tools/gpu_check.py 确认运行条件。

1. 克隆 https://github.com/index-tts/index-tts.git，进入仓库后运行 git lfs pull 和 uv sync --all-extras。
2. 使用官方建议的 Hugging Face CLI 下载：hf download IndexTeam/IndexTTS-2 --local-dir=checkpoints_2。
3. 运行 uv run tools/gpu_check.py，再运行 uv run webui.py --version 2 --model_dir ./checkpoints_2。用官方示例参考音频合成两次同一句短文本，一次启用情绪条件。

**验收** · 导出两份可正常解码的 WAV，记录采样率、时长和输出文件大小。听检文本是否完整，并记录有无明显截断或杂音。

**技术取舍** · FP16 或 CUDA 优化会改变延时、显存和数值输出。比较不同推理设置时固定参考音频和文本。

[IndexTTS 官方安装、权重下载与启动命令](https://github.com/index-tts/index-tts) · [IndexTTS2 模型权重](https://huggingface.co/IndexTeam/IndexTTS-2)

<a id="repro-seed-coder-func"></a>

## 用 Seed-Coder 8B 评测几道短函数题

[字节跳动 · Seed-Coder 代码模型](team-map.md#bytedance-seed-coder)

从公开指令权重生成短函数，并用自建单元测试核对正确性和边界行为。

**环境** · Python 与 PyTorch CUDA 环境，按官方 Transformers 示例加载模型。BF16 使用支持该精度且能装载 8B 权重的 GPU，有条件可用多卡 device_map。

1. 打开 ByteDance-Seed/Seed-Coder README 的 Transformers 小节，安装 PyTorch 与 Transformers，填入模型 ByteDance-Seed/Seed-Coder-8B-Instruct。
2. 用官方对话模板输入自编的短函数规格，例如稳定去重、合并闭区间及多键排序。固定生成长度并关闭采样，保存模型原始输出。
3. 从输出中提取函数，在本地隔离测试目录用自建样例和边界用例验证。记录能执行和通过全部测试的题数，单独统计格式错误。

**验收** · 至少三道题，每道题保存输入提示、输出函数和测试结果。固定参数重新运行时可对比输出和通过率。

**技术取舍** · 几道自编题适合做回归和了解运行流程。推理框架、提示模板和最大生成长度会明显影响输出。

[Seed-Coder 官方 Transformers 示例](https://github.com/ByteDance-Seed/Seed-Coder) · [Seed-Coder-8B-Instruct 公开权重](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Instruct)

<a id="repro-hunyuan-ocr-doc"></a>

## 运行 HunyuanOCR-1.5 单页文档解析

[腾讯 · HunyuanOCR](team-map.md#tencent-hunyuan-ocr)

用统一推理文档的 vLLM 本地路径，解析自制的标题、表格与数值小票。

**环境** · Linux、Python 3.12、支持官方统一推理环境的 CUDA 13 GPU、uv 与项目文档指定 vLLM 版本。设备环境不同可按官方页面选择独立配置。

1. 克隆 https://github.com/Tencent-Hunyuan/HunyuanOCR，使用 docs/inference/inference.md 安装统一推理依赖。
2. 下载权重：hf download tencent/HunyuanOCR --local-dir ./HunyuanOCR --exclude "v1.0/*"。运行 MODEL_PATH=./HunyuanOCR GPU=0 PORT=8000 bash inference/vLLM/serve.sh，并访问本地 127.0.0.1:8000/v1/models 检查模型就绪。
3. 自制 document.png 含中文标题和 2×2 表格。运行 python inference/vLLM/infer_vllm_client.py --image ./document.png --task-type doc_parse --model tencent/HunyuanOCR --port 8000 --max-tokens 4096。

**验收** · 保存模型输出、图片与人工参考文本。核对标题、数字和四个表格单元格是否齐全，并记录首轮耗时和输出长度。

**技术取舍** · 解析任务的输出长度和图像分辨率影响延时与显存。比较推理后端或加速方案时固定权重版本、输入和解码参数。

[HunyuanOCR 官方代码与本地运行示例](https://github.com/Tencent-Hunyuan/HunyuanOCR) · [官方统一推理指南](https://github.com/Tencent-Hunyuan/HunyuanOCR/blob/main/docs/inference/inference.md)

<a id="lab-deepseek-r1-ollama"></a>

## 在本地运行 DeepSeek-R1 1.5B 蒸馏版

[DeepSeek · DeepSeek-R1](team-map.md#deepseek-r1)

用小模型跑一个可核对输出的本地推理实验，记录首轮和预热后的生成速度。

**环境** · 装有 Ollama 的 Linux、macOS 或 Windows。CPU 模式可用于短提示测试，首次下载需要联网。

1. 按 Ollama 官方安装页安装并启动服务。Linux 手动启动时在一个终端运行 ollama serve。
2. 在另一个终端运行 ollama pull deepseek-r1:1.5b，确认所需模型下载完成。
3. 运行 ollama run deepseek-r1:1.5b --verbose，输入「把 17、31、8、13 从小到大排序，最终输出 JSON 数组」。
4. 退出后用相同提示再运行一次。保存模型标识、生成长度和 verbose 输出的 eval rate，区分下载或加载时间与推理时间。

**验收** · 模型应返回持续生成的内容，正确最终结果是 [8,13,17,31]。核对两次输出并记录实际速度。

**技术取舍** · 蒸馏小模型适合低成本联通和格式测试。做速度对比时固定模型标识、量化、输入、输出长度和硬件。

[DeepSeek-R1 官方项目及蒸馏说明](https://github.com/deepseek-ai/DeepSeek-R1) · [Ollama 模型标签与运行方法](https://ollama.com/library/deepseek-r1:1.5b) · [Ollama 官方安装页](https://ollama.com/download)

<a id="lab-zipformer-cpu-asr"></a>

## 用 Zipformer 在 CPU 转写配套示例音频

[小米 · Zipformer](team-map.md#xiaomi-zipformer)

从公开的 ONNX 权重和测试音频出发，跑一遍离线转写。

**环境** · Linux 或 macOS，按 Sherpa-ONNX 文档选择 CPU 版 CLI 或源码构建。准备 small-en 公开模型包。

1. 按官方安装说明构建 sherpa-onnx，确认生成 build/bin/sherpa-onnx-offline。
2. 从 Zipformer 模型页下载并解压 sherpa-onnx-zipformer-small-en-2023-06-26 模型包，保留 tokens.txt、三份模型文件和 test_wavs。
3. 执行 ./build/bin/sherpa-onnx-offline --tokens=./sherpa-onnx-zipformer-small-en-2023-06-26/tokens.txt --encoder=./sherpa-onnx-zipformer-small-en-2023-06-26/encoder-epoch-99-avg-1.int8.onnx --decoder=./sherpa-onnx-zipformer-small-en-2023-06-26/decoder-epoch-99-avg-1.onnx --joiner=./sherpa-onnx-zipformer-small-en-2023-06-26/joiner-epoch-99-avg-1.int8.onnx ./sherpa-onnx-zipformer-small-en-2023-06-26/test_wavs/0.wav。
4. 先与公开示例转写核对，再比较模型包内其他音频的结果、耗时和音频时长。

**验收** · CLI 应输出对应音频的英文转写。用耗时除以音频时长报告实时率，并记下线程数。

**技术取舍** · 模型包对应英语离线识别。对比量化影响时固定音频、解码方法和线程设置。

[Sherpa-ONNX 小型 Zipformer 文件与 CLI 示例](https://k2-fsa.github.io/sherpa/onnx/pretrained_models/offline-transducer/zipformer-transducer-models.html) · [Sherpa-ONNX 开源代码](https://github.com/k2-fsa/sherpa-onnx)

<a id="lab-mindspore-mnist-cpu"></a>

## 用 MindSpore 在 CPU 训练 MNIST

[华为 · 昇思 MindSpore](team-map.md#huawei-mindspore)

走完数据读取、梯度计算、训练日志、模型保存和重载预测。

**环境** · Linux x86-64 CPU。采用 MindSpore 官方安装页为本机选择兼容的 Python 和 CPU 版本。首次需下载 MNIST。

1. 新建 Python 虚拟环境。按官方安装选择器安装 CPU 环境，再运行 pip install download。
2. 按官方 Quick Start 顺序运行数据下载和 MnistDataset、datapipe、网络、损失函数和优化器示例。
3. 运行示例训练及测试循环，记录训练损失、测试准确率和运行时间。
4. 运行 save_checkpoint 与 load_checkpoint 示例，确认生成 model.ckpt。用同一测试样本对比存盘前后的预测。

**验收** · 训练打印 loss 和 test accuracy，模型文件能加载，在同一输入上再次输出预测标签。

**技术取舍** · 这是框架基本流程实验。评估硬件或框架性能时需要固定网络、种子和批量大小，再区分首轮编译和稳定运行时间。

[MindSpore 训练、测试与重载官方教程](https://www.mindspore.cn/tutorials/en/stable/beginner/quick_start.html) · [MindSpore 安装选择器](https://www.mindspore.cn/install)

<a id="lab-unitree-go2-mujoco"></a>

## 在本机 MuJoCo 起 Go2 仿真并读取状态

[宇树科技 · Unitree MuJoCo](team-map.md#unitree-mujoco)

用官方 Python 仿真与测试程序验证本机 DDS 通信和状态回传。

**环境** · Ubuntu 桌面环境、Python 虚拟环境、MuJoCo、unitree_sdk2_python 及其文档要求的 CycloneDDS。

1. 克隆 unitreerobotics/unitree_mujoco 与 unitreerobotics/unitree_sdk2_python，按两仓 README 安装 Python SDK 和仿真依赖。
2. 进入 unitree_mujoco/simulate_python，按 config.py 选择 Go2 并使用 README 给出的本机仿真 DDS 配置。
3. 在该目录运行 python3 ./unitree_mujoco.py，等 Go2 仿真窗口启动。
4. 在第二个终端从 simulate_python 目录运行 python3 ./test/test_unitree_sdk2.py，查看模拟位姿及状态数据。

**验收** · 仿真窗口展示 Go2 场景，测试进程持续打印模拟机器人状态。比对时间戳、关节数量及项目配置。

**技术取舍** · 结果可用于验证本机接口和状态传输。仿真步长、渲染和物理参数会影响时序与轨迹。

[Unitree MuJoCo 官方 Python 示例](https://github.com/unitreerobotics/unitree_mujoco) · [Unitree SDK2 Python 安装与接口](https://github.com/unitreerobotics/unitree_sdk2_python)

<a id="lab-mmdet-rtmdet-cpu"></a>

## 在 CPU 跑一次 RTMDet-tiny 目标检测

[OpenMMLab · MMDetection](team-map.md#openmmlab-mmdetection)

用固定配置、权重和图片做检测推理，观察可视化结果。

**环境** · Linux x86-64、Python 虚拟环境、CPU 版 PyTorch。使用 MMDetection 3.3.0 及官方兼容表中的 MMEngine 与 MMCV。

1. 按 MMDetection 官方 Get Started 安装 CPU 版 PyTorch、MMEngine 和带算子的兼容 MMCV。克隆 MMDetection 3.3.0 并在仓库根目录完成可编辑安装。
2. 运行 mim download mmdet --config rtmdet_tiny_8xb32-300e_coco --dest .，取得配置脚本和 checkpoint。
3. 从仓库根目录执行 python demo/image_demo.py demo/demo.jpg rtmdet_tiny_8xb32-300e_coco.py --weights rtmdet_tiny_8xb32-300e_coco_20220902_112414-78e30dcc.pth --device cpu。
4. 打开程序输出目录，检查示例图片上的类别、置信度和框的位置。

**验收** · 运行结束后应生成可视化和预测结果。改变分数阈值时记录检测框数量和置信度变化。

**技术取舍** · 一次示例只能验证推理接口。测精度需按固定 COCO 切分评估，测性能需固定尺寸、预热和线程数。

[MMDetection 3.3.0 官方安装及 CPU 示例](https://mmdetection.readthedocs.io/en/stable/get_started.html) · [MMDetection 推理输出说明](https://mmdetection.readthedocs.io/en/stable/user_guides/inference.html)

<a id="lab-vllm-serving-latency"></a>

## 用 vLLM 比较两档并发下的延迟与吞吐

[vLLM 社区 · vLLM](team-map.md#global-vllm)

固定模型和请求长度，用合成请求测首 Token 延迟、请求吞吐和输出 Token 吞吐。

**环境** · Linux，单张受所选 vLLM 版本支持的 CUDA GPU。固定 vLLM 与模型版本。下载 Qwen/Qwen2.5-0.5B-Instruct 权重。

1. 按官方 Quickstart 安装 vLLM，运行 vllm serve Qwen/Qwen2.5-0.5B-Instruct --host 127.0.0.1，确认本机服务启动。
2. 运行 vllm bench serve --model Qwen/Qwen2.5-0.5B-Instruct --dataset-name random --random-input-len 256 --random-output-len 128 --num-prompts 100 --max-concurrency 1 --ignore-eos --seed 42。
3. 将 --max-concurrency 改为 16，其余参数保持一致。先预热，再将两档各重复三次。

**验收** · 确认整批无失败请求。记录吞吐、首 Token 延迟 P50/P99 和输出 Token 吞吐，检查并发上升时尾延迟如何变化。

**技术取舍** · 合成请求适合控制长度和负载。换成实际流量前，补长短请求混合、突发到达以及相同前缀重用三类测试。

[vLLM Quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart/) · [vllm bench serve 参数](https://docs.vllm.ai/en/latest/cli/bench/serve/)
