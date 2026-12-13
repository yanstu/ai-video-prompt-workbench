# ai-video-prompt-workbench

面向 **MiniMax H3（海螺）**、**Wan3（通义万相）** 与 **Seedance** 的结构化 AI 视频提示词模板库、运镜/光影词典与零依赖 Python CLI 拼接工具。

Structured prompt template library, cinematography vocabulary, model selection matrix, and zero-dependency Python CLI builder for **MiniMax H3**, **Wan3**, and **Seedance** AI video generation workflows.

> 完整实测对比与一站式积分工作台接入指南：[MiniMax H3、Wan3 与 Seedance AI 视频生成怎么选？工作台实测对比与接入指南](https://shop.coolhs.com/blog/minimax-h3-wan3-seedance-video-workbench-guide)

## 三大主流模型选型对照 / Model Selection Matrix

| 维度 | MiniMax H3 (Hailuo) | Wan 3 (通义万相) | Seedance |
| --- | --- | --- | --- |
| **核心优势** | 人物微表情自然、物理惯性真实、电影级推拉环绕运镜极稳 | 中英双语理解强、国风/动漫光影出众、多主体交互稳定 | 节奏明快、舞蹈动作连贯、首尾帧丝滑转场、竖屏信息流适配好 |
| **最佳场景** | 电影剧情镜头、人物特写、产品微距展示、美食慢动作 | 东方武侠/仙侠、二次元番剧、3D 工业拆解、中文提示词直出 | 9:16 竖屏带货、街舞动作卡点、昼夜延时首尾帧过渡 |
| **提示词建议** | 英文电影镜头语言 + 明确焦段（35mm/85mm/100mm macro） | 中英文均可，直接写清景别、布光与材质反光 | 强调动作起止状态与节奏，避免单镜头塞过多场景切换 |
| **推荐画幅** | `16:9` / `9:16` / `1:1` | `16:9` / `9:16` / `4:3` | `9:16` / `16:9` |

## 提示词四段式工程结构

所有模板均遵循经过多轮抽卡验证的四段式结构：

```text
[1. 景别与运镜 Camera] + [2. 主体与动作 Subject & Motion] + [3. 环境与布光 Lighting & Atmosphere] + [4. 质感与一致性约束 Lens & Stability]
```

- **单镜头单一主运镜**：一次只给一个明确运镜（如 `slow 180-degree orbit` 或 `low-angle Steadicam tracking`），避免同时写“拉远+环绕+俯冲”导致主体崩坏。
- **物理细节锚定**：补充衣料褶皱、雨滴溅射、液体黏度、玻璃焦散等可渲染物理线索，比堆砌 `8K, masterpiece` 更有效。
- **一致性收尾**：加入 `consistent wardrobe and gait throughout` 或 `faithful facial identity from first frame to last` 降低中后段漂移。

## 快速使用 CLI / Quick Start

仅需 Python 3.9+，无需安装任何第三方库：

```bash
git clone https://github.com/yanstu/ai-video-prompt-workbench.git
cd ai-video-prompt-workbench

# 1. 查看全部 10 套场景模板及推荐模型
python3 prompt_builder.py --list

# 2. 基于默认参数渲染商业产品环绕镜头提示词
python3 prompt_builder.py --template product-hero-orbit

# 3. 自定义主体与光影并导出 JSON（便于批量对接工作台 API）
python3 prompt_builder.py \
  --template product-hero-orbit \
  --model minimax-h3 \
  --set "subject=matte titanium espresso machine with steam wand" \
  --set "lighting=warm morning window key light with crisp chrome highlights" \
  --json

# 4. 运行模板结构与变量渲染测试
python3 -m unittest discover -s tests -v
```

## 后期工程与延伸阅读

- [FFmpeg 后期统一封装与规格清单](docs/ffmpeg-postprocess-checklist.md)
- [MiniMax H3、Wan3 与 Seedance 实测对比与工作台接入指南](https://shop.coolhs.com/blog/minimax-h3-wan3-seedance-video-workbench-guide)
- [短视频帧级去重、千川去暗水印与无人直播音频随机扰动实操原理](https://shop.coolhs.com/blog/short-video-dedup-audio-perturbation-guide)
- [一站式聚合 Wan3 / MiniMax H3 / Seedance 工作台入口（牧野工作台积分）](https://shop.coolhs.com/products/muye-credits)

## License

MIT
