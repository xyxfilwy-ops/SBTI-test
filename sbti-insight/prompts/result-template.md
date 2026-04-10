# SBTI 情绪洞察版 - 测试结果页模板

## 一、标准结果页结构

```
┌─────────────────────────────────────┐
│  📊 今日精神状态报告                  │
├─────────────────────────────────────┤
│  【人格标签】{name_zh} {name_en}       │
│  "{slogan}"                          │
│                                      │
│  【情绪雷达】                         │
│  能量值 ████████░░ {energy}%         │
│  情绪效价 ░░░░░░░░██ {valence}       │
│  掌控感 ██████░░░░░ {control}%       │
│                                      │
│  【情绪解读】                         │
│  {interpretation}                    │
│                                      │
│  【正向建议】（{strategy_name}）       │
│  {regulation_advice}                 │
│                                      │
│  【Doggie 说】                        │
│  🐕 "{doggie_quote}"                 │
│                                      │
│  [再测一次] [分享结果] [查看详情]     │
└─────────────────────────────────────┘
```

## 二、详细结果页（可选展开）

```
┌─────────────────────────────────────┐
│  📈 五维情绪详情                      │
├─────────────────────────────────────┤
│  能量状态：{energy_score}/100        │
│  ████████░░░░                        │
│  - 昨晚睡眠质量：{sleep_quality}     │
│  - 当天体力状态：{physical_energy}   │
│  - 精神集中度：{mental_focus}        │
│                                      │
│  情绪效价：{valence_score}           │
│  ░░░░░░░░██░░                        │
│  - 正负情绪倾向：{emotion_tendency}  │
│  - 压力感知：{stress_level}          │
│  - 期待程度：{anticipation}          │
│                                      │
│  社交状态：{social_score}/100        │
│  ██████░░░░░░                        │
│  - 社交意愿：{social_willingness}    │
│  - 人际连接感：{connection_feeling}  │
│  - 归属感：{belonging}               │
│                                      │
│  掌控感：{control_score}/100         │
│  ████████░░░░                        │
│  - 生活掌控度：{life_control}        │
│  - 应对能力：{coping_ability}        │
│  - 未来确定性：{future_clarity}      │
│                                      │
│  意义感：{meaning_score}/100         │
│  ████░░░░░░░░                        │
│  - 生活意义感：{life_meaning}        │
│  - 价值感：{self_worth}              │
│  - 目标清晰度：{goal_clarity}        │
└─────────────────────────────────────┘
```

## 三、调节建议详细页

```
┌─────────────────────────────────────┐
│  💡 今日行动建议                      │
├─────────────────────────────────────┤
│  基于 {strategy_name} 策略           │
│                                      │
│  📍 核心原理：                        │
│  {strategy_principle}                │
│                                      │
│  🎯 具体步骤：                        │
│  {action_steps}                      │
│                                      │
│  ⏰ 建议时长：{duration}              │
│                                      │
│  💪 预期效果：                        │
│  {expected_outcome}                  │
│                                      │
│  📝 完成打卡：                        │
│  [我做到了！] [太难了，换个简单的]    │
└─────────────────────────────────────┘
```

## 四、分享卡片文案模板

### 小红书风格
```
今日确诊：{name_zh} {name_en}
"{slogan}"

能量值：{energy}% | 情绪效价：{valence} | 掌控感：{control}%

🐕 Doggie 说："{doggie_quote}"

测测你的今日精神状态 → [链接]
#SBTI #情绪测试 #精神状态 #自我觉察
```

### 朋友圈风格
```
今日 SBTI：{name_zh}
"{slogan}"

🐕 {doggie_quote}

#今日精神状态
```

### 微博风格
```
【今日 SBTI 测试】
人格标签：{name_zh} ({name_en})
情绪状态：{emotion_type}
能量值：{energy}/100

"{slogan}"

🐕 Doggie 陪伴你："{doggie_quote}"

#SBTI人格测试# #情绪觉察#
```

## 五、封面图生成提示词

### 通用模板
```
A cute Shiba Inu dog character named Doggie, 
expressing the emotion of {emotion_type}, 
{doggie_visual_description}, 
warm color palette with soft orange and beige tones, 
hand-drawn illustration style, 
centered composition, 
simple background, 
clean and healing atmosphere,
text overlay: "{slogan}" in Chinese
```

### 各人格具体提示词

#### 死者 (DEAD)
```
A cute Shiba Inu dog lying on the ground completely exhausted, 
tongue hanging out loosely, eyes half-closed and unfocused, 
body language showing complete depletion and numbness,
warm but muted colors, soft lighting,
hand-drawn illustration style, healing atmosphere,
text: "精神已入土，肉体在苟活"
```

#### 吗喽 (MALO)
```
A cute Shiba Inu dog lying lazily on a tree branch,
eyes half-open half-closed, relaxed but lifeless pose,
gentle and slow expression, no urgency,
soft warm colors, cozy atmosphere,
hand-drawn illustration style,
text: "拒绝内卷的树栖灵魂"
```

#### 送钱者 (ATM_ER)
```
A cute Shiba Inu dog being pulled by multiple hands from different directions,
expression showing helplessness but gentle acceptance,
tired but kind eyes, body leaning slightly,
warm colors with soft edges,
hand-drawn illustration style, healing atmosphere,
text: "人形提款机，总在付出"
```

#### 狗屎人 (SHIT)
```
A cute Shiba Inu dog with furrowed brows and downturned mouth,
but tail still wagging slightly, showing inner conflict,
one eye squinting with frustration,
warm colors with slightly darker undertones,
hand-drawn illustration style,
text: "骂世界一团糟，却默默收拾"
```

#### 自我攻击者 (IMSB)
```
A cute Shiba Inu dog looking down at the ground,
ears drooping down, eyes showing self-blame and guilt,
small posture, slightly hunched,
soft melancholic colors, gentle atmosphere,
hand-drawn illustration style,
text: "习惯性自我否定"
```

#### 装死者 (ZZZZ)
```
A cute Shiba Inu dog pretending to sleep with closed eyes,
mouth slightly open, but one eye peeking secretly,
body language showing avoidance,
soft muted colors, cozy atmosphere,
hand-drawn illustration style,
text: "上班装死，社交装死"
```

#### 孤儿 (SOLO)
```
A cute Shiba Inu dog sitting alone, 
looking into the distance with longing,
tail tucked close to body, small and isolated,
soft lonely atmosphere but warm undertones,
hand-drawn illustration style,
text: "低自我价值，'莫挨老子'"
```

#### 僧人 (MONK)
```
A cute Shiba Inu dog sitting in meditation pose,
eyes closed peacefully, lotus flowers floating nearby,
serene and calm expression, no desire in eyes,
soft ethereal colors, spiritual atmosphere,
hand-drawn illustration style,
text: "没有世俗欲望"
```

#### 拿捏者 (CTRL)
```
A cute Shiba Inu dog standing alert with bright focused eyes,
front paws crossed confidently, tail high,
expression showing control and determination,
vibrant warm colors, energetic atmosphere,
hand-drawn illustration style,
text: "凡事都要掌控"
```

#### 哦不人 (OH_NO)
```
A cute Shiba Inu dog with wide open worried eyes,
ears standing straight up in alarm,
expression showing catastrophic thinking and anxiety,
slightly cooler color palette,
hand-drawn illustration style,
text: "灾难幻想大师"
```

#### 小丑 (JOKER)
```
A cute Shiba Inu dog wearing a small jester hat,
big smile on face but a single tear falling,
happy facade with hidden sadness,
colorful but soft palette,
hand-drawn illustration style,
text: "永远在搞笑，永远在破防"
```

#### 尤物 (SEXY)
```
A cute Shiba Inu dog striding confidently,
head held high, fur shiny and glowing,
tail wagging high, radiant energy,
bright vibrant colors, shining atmosphere,
hand-drawn illustration style,
text: "行走的聚光灯"
```

---

*模板会根据用户反馈持续优化迭代*
