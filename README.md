# SBTI - 今日精神状态快照

> **SBTI = Today's Mental State Snapshot**
> 一款基于心理学理论的 AI 驱动的情绪洞察测试工具

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🌟 项目概述 | Project Overview

**SBTI (Today's Mental State Snapshot)** 是一款精心设计的情绪洞察测试工具，通过 15 道精心设计的题目，深入分析您当前的精神状态，并生成个性化的解读报告。

借助 **Doggie IP** 的温暖陪伴式体验，SBTI 不仅提供专业的心理分析，还以可爱、亲切的方式呈现结果，让自我探索变得轻松愉快。

---

## 📋 功能特点 | Features

| 特性 | 描述 |
|------|------|
| 🧠 **智能题库** | 15 道核心题目 × 3 种提问风格（直觉感受型、情境代入型、反向验证型） |
| 🏷️ **12 种人格标签** | 涵盖情绪波动、内在动机、社交模式等多个维度 |
| 🎨 **情绪调节策略** | 基于 James Gross 情绪调节模型，提供个性化建议 |
| 📊 **可视化报告** | 生成精美 HTML 报告，支持截图分享 |
| 🐕 **Doggie IP 陪伴** | 温暖治愈的 IP 角色全程陪伴，减少测试距离感 |

---

## 🚀 使用方法 | Quick Start

### 1. 运行测试

```bash
# 进入项目目录
cd sbti-insight

# 安装依赖
pip install -r requirements.txt  # 如有需要

# 运行报告生成器
python templates/report_generator.py
```

### 2. 回答问题

根据直觉选择最符合您当前状态的选项，测试约需 **3-5 分钟**。

### 3. 获取报告

测试完成后，系统将生成个性化的 HTML 报告，包含：
- 🧩 您的核心人格标签
- 📈 情绪状态雷达图
- 💡 情绪调节建议
- 🎯 后续行动指引

---

## 🔬 理论依据 | Theoretical Foundation

SBTI 基于以下经过验证的心理学模型：

### 核心理论

| 理论 | 贡献者 | 应用 |
|------|--------|------|
| **PANAS** | Watson, Clark & Tellegen (1988) | 正负情绪维度测量 |
| **PERMA** | Seligman (2011) | 幸福五要素模型 |
| **EPOCH** | Kern et al. (2014) | 积极心理学人格维度 |
| **情绪调节模型** | James Gross (1998) | 5 类情绪调节策略 |

### 问题设计

- **直觉感受型**：直接询问情感状态
- **情境代入型**：通过生活场景触发真实反应
- **反向验证型**：交叉验证确保结果准确性

---

## 📁 文件结构 | Project Structure

```
SBTI-test/
├── README.md                          # 项目说明文档
├── .gitignore                         # Git 忽略文件
├── sbti-insight/                      # 核心 skill 目录
│   ├── SKILL.md                       # Skill 主配置文件
│   ├── config.yaml                    # 系统配置
│   ├── questions/
│   │   ├── questions.json             # 原始题库
│   │   └── questions_v2.json          # 优化版题库
│   ├── personalities/
│   │   └── personalities.json          # 12 种人格标签定义
│   ├── strategies/
│   │   └── regulation.json            # 情绪调节策略库
│   ├── prompts/
│   │   ├── doggie-character.md        # Doggie IP 角色设定
│   │   └── result-template.md         # 结果解读模板
│   └── templates/
│       ├── report.html                # 报告 HTML 模板
│       ├── personality-colors.json     # 人格色彩配置
│       └── report_generator.py        # 报告生成脚本
```

---

## 🎯 人格标签 | Personality Labels

| 编号 | 标签 | 描述 |
|------|------|------|
| 1 | 🌊 情绪海浪型 | 情绪起伏明显，善于感知细微变化 |
| 2 | 🔥 能量火山型 | 内在驱动强烈，行动力充沛 |
| 3 | 🌿 内敛森林型 | 安静内省，深度思考者 |
| 4 | 🎭 社交星辰型 | 善于社交，影响力强 |
| 5 | 🛡️ 守护天使型 | 重视安全感，谨慎决策 |
| 6 | 🎨 创意艺术家型 | 想象力丰富，追求独特表达 |
| 7 | ⚖️ 平衡行者型 | 追求均衡，适应力强 |
| 8 | 🌅 乐观晨曦型 | 积极向上，充满希望 |
| 9 | 🌙 敏感月光型 | 细腻敏感，同理心强 |
| 10 | 🎯 目标猎手型 | 目标导向，执行力强 |
| 11 | 🧘 内在平静型 | 心态平和，不易受外界干扰 |
| 12 | 🔄 成长进化型 | 持续学习，不断突破自我 |

---

## 💻 技术架构 | Technical Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                       │
│              (HTML Report + Doggie IP)                 │
└─────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│                  Report Generator                       │
│              (Python + Jinja2 Template)                │
└─────────────────────────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                   ▼
┌───────────────┐  ┌───────────────┐  ┌───────────────────┐
│ Question Bank │  │ Personality   │  │ Regulation       │
│  (15×3种风格) │  │ Labels (12种) │  │ Strategies       │
└───────────────┘  └───────────────┘  └───────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────┐
│              Psychological Models                        │
│     PANAS  ·  PERMA  ·  EPOCH  ·  Gross Model           │
└─────────────────────────────────────────────────────────┘
```

---

## 🙏 致谢 | Acknowledgments

### 开源项目

- **Jinja2** - 强大的模板引擎
- **Python** - 简洁高效的编程语言

### 心理学理论

感谢以下学者和研究人员的开创性工作：

- **James Gross** - 情绪调节过程模型
- **Martin Seligman** - PERMA 幸福模型
- **David Watson & Lee Anna Clark** - PANAS 情绪量表
- **Kern et al.** - EPOCH 积极心理学量表

### 灵感来源

- Coze 平台的 AI Agent 生态
- 所有参与测试反馈的社区成员

---

## 📜 许可证 | License

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

---

## 🤝 贡献 | Contributing

欢迎提交 Issue 和 Pull Request！

---

<div align="center">

**Made with ❤️ by xyxfilwy-ops**

*探索内心，看见更好的自己*

</div>
