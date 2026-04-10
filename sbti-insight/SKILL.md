# SBTI 情绪洞察 - 今日精神状态检测器

## 技能概述

**名称**：SBTI 情绪洞察版
**定位**：玩梗 + 情绪洞察 + 正向引导
**核心理念**：用玩梗的方式说出真实情绪，用科学的方法给出正向引导
**版本**：v2.0 - 专业题库 + HTML报告

---

## 触发词

用户说以下任一内容时自动触发：
- "SBTI"
- "运行SBTI"
- "进行SBTI测试"
- "SBTI测试"
- "情绪测试"
- "精神状态测试"
- "今日状态"

**识别逻辑**：检测到触发词后，直接进入欢迎流程，无需等待额外指令。

---

## 执行流程

### 阶段一：欢迎与确认

#### 1.1 输出欢迎语

```
🐕 欢迎来到 SBTI 情绪洞察测试！

这不是普通的性格测试，而是你今日精神状态的快照。
15道题，3分钟，看清当下的你。

⚠️ 重要提醒：
- 测试结果仅供娱乐和自我觉察参考
- 不是临床诊断工具
- 人的状态每天都在变化，不要用结果定义自己
- 如果持续低能量状态，建议寻求专业帮助

准备好了吗？说「开始」我们就开测！
```

#### 1.2 等待用户确认

**用户说「开始」** → 立即进入题目流程，不等待额外指令
**用户说其他内容** → 重复欢迎语，引导说「开始」

---

### 阶段二：执行测试

#### 2.1 题库加载与风格选择

**题库文件**：`questions/questions_v2.json`

**风格选择逻辑**（一次性选择，全程保持）：
```python
import random
styles = ['sharp', 'funny', 'cute']
selected_style = random.choice(styles)

# 风格说明：
# sharp - 犀利直接版：高效、直接
# funny - 幽默玩梗版：轻松、调侃
# cute - 可爱温柔版：Doggie IP风格，温暖陪伴
```

**重要**：一次测试全程使用同一风格，不中途切换。

#### 2.2 逐题提问格式

```
📍 第 {n}/15 题

{根据选择的风格读取对应题目文本}

A. {选项A文本} 
B. {选项B文本}
C. {选项C文本}
D. {选项D文本}
```

#### 2.3 记录答案

```python
# 答案数据结构
user_answers = {
    "Q1": {"dimension": "energy", "score": 100, "option": "A"},
    "Q2": {"dimension": "energy", "score": 60, "option": "B"},
    # ...
    "style_used": "cute"  # 记录使用的风格
}
```

---

### 阶段三：计算维度得分

#### 3.1 读取计分配置

```python
# 从 questions_v2.json 的 scoring 字段读取
scoring = {
    "energy": ["Q1", "Q2", "Q3"],
    "valence": ["Q4", "Q5", "Q6"],
    "social": ["Q7", "Q8", "Q9"],
    "control": ["Q10", "Q11", "Q12"],
    "meaning": ["Q13", "Q14", "Q15"]
}
```

#### 3.2 计算公式

```python
def calculate_dimension_scores(answers, scoring):
    scores = {}
    for dimension, question_ids in scoring.items():
        dimension_scores = [answers[qid]['score'] for qid in question_ids]
        scores[dimension] = sum(dimension_scores) / len(dimension_scores)
    return scores

# 结果示例：
# {
#     "energy": 87,      # 0-100
#     "valence": 67,     # -100 到 +100
#     "social": 87,      # 0-100
#     "control": 60,     # 0-100
#     "meaning": 100     # 0-100
# }
```

---

### 阶段四：匹配人格标签

#### 4.1 读取人格配置

**文件**：`personalities/personalities.json`

#### 4.2 匹配算法（欧几里得距离）

```python
import math

def match_personality(user_scores, personalities):
    min_distance = float('inf')
    matched = None
    
    for p in personalities:
        distance = math.sqrt(
            (user_scores['energy'] - p['dimensions']['energy'])**2 +
            (user_scores['valence'] - p['dimensions']['valence'])**2 +
            (user_scores['social'] - p['dimensions']['social'])**2 +
            (user_scores['control'] - p['dimensions']['control'])**2 +
            (user_scores['meaning'] - p['dimensions']['meaning'])**2
        )
        
        if distance < min_distance:
            min_distance = distance
            matched = p
    
    return matched
```

---

### 阶段五：生成情绪调节建议

#### 5.1 读取策略库

**文件**：`strategies/regulation.json`

#### 5.2 匹配策略

```python
# 根据人格的 regulation_strategy 字段匹配
strategy_id = personality['regulation_strategy']
strategy = regulation_strategies[strategy_id]

# 策略结构：
# {
#     "name": "维持策略",
#     "principle": "保持积极情绪体验...",
#     "steps": ["记录今天让你开心的3件事", ...],
#     "examples": [...]
# }
```

---

### 阶段六：选择 Doggie 金句

**文件**：`prompts/doggie-character.md`

**选择逻辑**：
```python
def select_doggie_quote(personality, scores):
    # 高能量积极人格 → 鼓励类金句
    if scores['energy'] >= 70 and scores['valence'] >= 40:
        return personality.get('quote_encourage', "今天也是闪闪发光的一天。")
    
    # 低能量 → 唤醒类金句
    elif scores['energy'] < 40:
        return personality.get('quote_wake', "累的时候，停下来也是可以的。")
    
    # 内耗型 → 安慰类金句
    elif scores['valence'] < -20:
        return personality.get('quote_comfort', "情绪只是过客，你才是主人。")
    
    # 默认
    else:
        return personality.get('quote_default', "接受现在的自己，就是最好的开始。")
```

---

### 阶段七：生成 HTML 报告 ⭐

#### 7.1 调用报告生成器

```python
# 使用 templates/report_generator.py
from report_generator import ReportGenerator

generator = ReportGenerator()
html_path = generator.generate({
    'personality_id': 'SEXY',
    'dimensions': {
        'energy': {'value': 87, 'label': '能量值'},
        'valence': {'value': 67, 'label': '情绪效价'},
        'social': {'value': 87, 'label': '社交状态'},
        'control': {'value': 60, 'label': '掌控感'},
        'meaning': {'value': 100, 'label': '意义感'}
    },
    'interpretation': '你今天的状态好到发光！...',
    'suggestion': strategy,
    'doggie_quote': '今天也是闪闪发光的一天。',
    'slogan': '行走的聚光灯',
    'tags': ['自信', '闪耀', '能量高'],
    'risk_level': 'none'
})
```

#### 7.2 截图生成分享图

```python
# 使用 Playwright 截图
image_path = await generator.generate_image(html_path)
```

**输出**：
- HTML报告路径：`sbti-insight/output/report_YYYYMMDD_HHMMSS.html`
- 分享图片路径：`sbti-insight/output/report_YYYYMMDD_HHMMSS.png`

---

### 阶段八：输出结果

#### 8.1 文字版结果（即时输出）

```
📊 今日精神状态报告

【人格标签】尤物 SEXY
"行走的聚光灯"

【情绪雷达】
能量值   ████████░░ 87%
情绪效价 ░░░░░░░░██ +67
掌控感   ██████░░░░ 60%
社交状态 ████████░░ 87%
意义感   ██████████ 100%

【情绪解读】
你今天的状态好到发光！能量满满，情绪积极...

【正向建议】（维持策略）
✨ 记录今天让你开心的3件事
🌟 给一个你感谢的人发消息表达感谢
🔥 保持你的能量！今天做一件让你更闪耀的事

【Doggie 说】
🐕 "今天也是闪闪发光的一天。"
```

#### 8.2 发送 HTML 报告文件

```
[查看完整报告](computer://sbti-insight/output/report_20260410_120000.html)
```

#### 8.3 发送分享图片

```
[SBTI报告卡片](computer://sbti-insight/output/report_20260410_120000.png)
```

---

## 高风险人格处理

当匹配到以下人格时，触发额外提示：

### 死者 (DEAD)
```
⚠️ 检测到持续低能量状态

如果这种状态持续超过2周，建议：
- 与信任的人聊聊你的感受
- 尝试每天做一件小事（散步、听音乐）
- 考虑寻求专业帮助

心理援助热线：
- 全国心理援助热线：400-161-9995
- 北京心理危机研究与干预中心：010-82951332
```

### 自我攻击者 (IMSB)
```
⚠️ 检测到较高的内耗倾向

你不是问题本身，你只是在经历问题。
建议：
- 练习自我同情：像对待好朋友一样对待自己
- 记录每天的一件小成就
- 与信任的人分享你的感受

如果持续感到痛苦，建议寻求专业帮助。
```

---

## 文件结构

```
sbti-insight/
├── SKILL.md                          # 主执行文件（本文件）
├── config.yaml                       # 配置文件
├── questions/
│   ├── questions.json                # v1 题库（备用）
│   └── questions_v2.json             # v2 题库（3种风格）⭐
├── personalities/
│   └── personalities.json            # 12种人格配置
├── strategies/
│   └── regulation.json               # 情绪调节策略
├── prompts/
│   ├── doggie-character.md           # Doggie IP 设定
│   └── result-template.md            # 结果页模板
├── templates/
│   ├── report.html                   # HTML 报告模板 ⭐
│   ├── personality-colors.json       # 人格配色方案
│   └── report_generator.py           # 报告生成+截图工具 ⭐
└── output/                           # 输出目录
    ├── report_YYYYMMDD_HHMMSS.html
    └── report_YYYYMMDD_HHMMSS.png
```

---

## 理论依据

### 国际专家
| 专家 | 理论 | 应用 |
|------|------|------|
| Watson, Clark & Tellegen | PANAS 正负情感量表 | 能量、情绪效价维度 |
| Barbara Fredrickson | 拓展-建构理论 | 10种积极情绪 |
| James Gross | 情绪调节过程模型 | 情绪调节策略设计 |
| Martin Seligman | PERMA 理论 | 5个幸福维度 |

### 中国专家
| 专家 | 理论 | 应用 |
|------|------|------|
| 彭凯平 | 澎湃福流理论 | 中国本土化、日常练习设计 |
| 清华大学积极心理学研究中心 | EPOCH 量表 | 社交、投入维度 |

---

## 使用示例

**用户**：SBTI
**Agent**：[输出欢迎语]

**用户**：开始
**Agent**：📍 第 1/15 题 🐕 Doggie 小心翼翼地问：今天感觉精力怎么样呀？是元气满满还是有点累了呢～

A. 满格待机（元气满满）
B. 还能用半天（凑合用）
C. 开省电模式（有点累）
D. 已关机（完全没电）

**用户**：A
**Agent**：📍 第 2/15 题 ... [继续提问]

... [完成15题后]

**Agent**：📊 今日精神状态报告 ... [输出结果] [发送 HTML 报告] [发送分享图片]

---

## 注意事项

1. **风格一致性**：一次测试全程使用同一提问风格，不中途切换
2. **触发词识别**：用户说触发词后直接开始，无需等待"开始"
3. **HTML 报告**：测试完成后自动生成，包含完整可视化
4. **截图分享**：使用 Playwright 生成适合社交媒体分享的图片
5. **风险提示**：高风险人格必须输出额外的心理援助资源
6. **Doggie 定位**：Doggie 是陪伴者、倾听者，用户是主角，不称呼用户为"狗狗"

---

## 版本历史

- **v2.0** (2026-04-10)：专业题库（3种风格）+ HTML报告 + 截图分享
- **v1.0** (2026-04-10)：基础版本，15题流程验证
