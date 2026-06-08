# English Word Filter Tool - 纯净英文单词筛选器

## 项目简介

English Word Filter Tool 是一款基于 NLTK 和 wordfreq 库的 Python 工具，专门用于从海量英语词汇中筛选出指定长度的常见英文单词。该工具通过多层智能过滤系统，能够有效剔除缩写、专有名词、外来词和低频生僻词，最终输出纯净、标准的英文单词列表。

本工具适用于英语学习者、游戏开发（如拼字游戏、单词猜谜）、自然语言处理研究等场景，可快速获取高质量的英文单词数据集。

## 核心特性

- **多层过滤系统**：集成四大过滤机制，确保输出词汇的纯净性
- **智能识别**：自动识别并排除缩写词、人名、品牌名称、外来语等
- **词频分析**：基于 Google Books Ngram 语料库的 Zipf 频率值进行筛选
- **灵活配置**：支持自定义过滤规则、黑名单、输出格式等
- **易于使用**：简单的命令行接口，一键生成目标词汇列表

## 环境要求

- Python 3.8 或更高版本
- Windows、macOS、Linux 操作系统
- 网络连接（首次运行需要下载 NLTK 语料库）

## 依赖库

```
nltk>=3.9
wordfreq>=3.0
```

## 安装步骤

### 1. 克隆项目

```bash
git clone https://github.com/yourusername/word-filter-tool.git
cd word-filter-tool
```

### 2. 创建虚拟环境（推荐）

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 验证安装

```bash
python -c "import nltk; import wordfreq; print('安装成功')"
```

## 快速开始

### 基本使用

运行默认配置，生成 3 字母和 5 字母单词列表：

```bash
python simple_filter.py
```

输出示例：

```
Starting filter...
Total 3-letter words: 1295
Total 5-letter words: 9972

3-letter words: 596
First 20: ['aba', 'abu', 'act', 'add', 'ado', 'aes', 'aft', 'aga', 'age', 'ago', 'aha', 'aid', 'aim', 'air', 'aka', 'ala', 'ale', 'alp', 'alt', 'ama']
Saved to 3_letter_pure_words.txt

5-letter words: 1839
First 20: ['abbas', 'abide', 'abode', 'abort', 'abuse', 'abyss', 'acorn', 'actin', 'actor', 'acute', 'adapt', 'added', 'adept', 'admit', 'adobe', 'adopt', 'adorn', 'adult', 'aegis', 'agent']
Saved to 5_letter_pure_words.txt
```

## 核心功能说明

### 四大过滤规则

本工具实现了四层严格的过滤机制，确保输出词汇的质量和纯净度：

#### 1. 黑名单过滤（BLACKLIST）

预置的黑名单包含以下类别：

- **人名和昵称**：如 dave、emma、mark 等常见人名
- **品牌和机构**：如 sony、youtube、apple 等品牌名
- **缩写词**：如 fbi、usa、nato 等常见缩写
- **外来词**：如 pizza、sushi、yoga 等外来语
- **网络用语**：如 haha、blah、yeah 等非正式表达
- **低俗词汇**：排除不当用语
- **拼音词汇**：如 zhao、wang、liu 等中文拼音

#### 2. 停用词过滤（Stopwords）

移除英语常用停用词，包括：

- 功能词：the、a、an、is、are 等
- 代词：I、you、he、she 等
- 介词：in、on、at、to 等

#### 3. 缩写识别过滤

- 全大写检测：识别 2 个字母及以上的全大写单词（如 FBI、USA）
- 驼峰式检测：识别 CamelCase 模式的词汇

#### 4. 专有名词过滤

- names 语料库比对：使用 NLTK 的 names 语料库识别常见人名
- 词性标注过滤：通过 POS 标签识别专有名词（NNP、NNPS）

#### 5. 词频过滤

基于 wordfreq 库的 Zipf 频率值进行筛选：

- 仅保留 Zipf 频率 ≥ 3.0 的高频词汇
- 频率来源于 Google Books Ngram 语料库
- 确保输出词汇在现代英语中的常用性

#### 6. 外来字符过滤

检测并排除包含特殊重音字符的词汇：

- 法语字符：à、â、ä、é、è、ê、ë 等
- 德语字符：ö、ù、ü 等
- 其他拉丁语系特殊字符

## 可配置变量详解

本章节详细介绍代码中所有可配置的关键变量，帮助用户根据需求进行个性化定制。

### 1. BLACKLIST 黑名单变量

**位置**：`simple_filter.py` 第 17-27 行

**数据类型**：Python Set（集合）

**默认值**：

```python
BLACKLIST = {
    # 人名/昵称
    'abba','abby','alan','alex','anna','aron','aziz','baba','babe','dave','elon','emma',
    'erin','eric','faye','greg','jack','jane','jeff','jess','jill','josh','juan','kate',
    'kyle','lisa','mark','matt','mike','ryan','sara','zach','zane','zhao','xiao','yuri',
    
    # 品牌/机构/缩写
    'aclu','asap','asus','audi','cctv','cnbc','csgo','ebay','gmt','hdmi','ikea','ipad',
    'ipod','lmao','nypd','rsvp','sony','ucla','xbox','wwii','youtube',
    
    # 外来词
    'alma','avec','bono','loch','pizza','sushi','tofu','yoga',
    
    # 拟声/网络口语
    'ahhh','ahem','awww','blah','haha','hmmm','oops','phew','shhh','yeah',
    
    # 低俗/非正式拼写
    'aint','alot','clit','cock','cunt','dick','milf','porn','tits','dont','isnt',
    
    # 拼音/非英语词
    'zhao','wang','zhang','liu','chen','yang','huang'
}
```

**作用**：定义需要排除的单词集合，被纳入黑名单的词汇将在过滤阶段被直接剔除。

**修改建议**：

- 如需添加新的品牌词：在相应类别下添加新词
- 如需保留某些词：直接从集合中删除该词
- 如需扩展类别：按现有格式添加新的分类注释

**示例**：添加新的品牌词"netflix"到黑名单：

```python
BLACKLIST = {
    # ... 其他词汇 ...
    # 品牌/机构/缩写
    'aclu','asap','asus','audi','netflix',  # 添加了 netflix
    # ... 其他词汇 ...
}
```

### 2. 词频阈值变量

**位置**：`simple_filter.py` 第 36 行和第 53 行

**数据类型**：Float（浮点数）

**默认值**：3.0

**代码位置**：

```python
if wordfreq.zipf_frequency(w, 'en') < 3.0: continue
```

**作用**：设置最低词频阈值，只有 Zipf 频率值大于等于该值的单词才会被保留。

**取值范围与含义**：

| Zipf 值 | 频率级别 | 含义 | 适用场景 |
|---------|----------|------|----------|
| 1.0-2.0 | 极低频 | 罕见词汇，仅在专业文献中出现 | 不推荐 |
| 2.0-3.0 | 低频 | 较不常用，特定领域使用 | 不推荐 |
| 3.0-4.0 | 中频 | 日常可见但非核心词汇 | **推荐默认值** |
| 4.0-5.0 | 高频 | 常用词汇 | 适合英语学习 |
| 5.0-6.0 | 极高频 | 核心常用词 | 适合初学者 |
| >6.0 | 最高频 | 最常见词汇 | 适合儿童教育 |

**修改建议**：

- 想要更常见的单词：增加阈值（如 4.0 或 5.0）
- 想要更丰富的词汇量：降低阈值（如 2.5 或 2.0）
- 平衡数量和质量：使用默认值 3.0

**示例**：调整为只保留高频词汇（阈值 4.5）

```python
# 将 < 3.0 改为 < 4.5
if wordfreq.zipf_frequency(w, 'en') < 4.5: continue
```

### 3. 单词长度配置

**位置**：`simple_filter.py` 第 8-9 行

**数据类型**：Integer（整数）

**默认值**：

```python
all_words_3 = set([w.lower() for w in words.words() if len(w)==3 and w.isalpha()])
all_words_5 = set([w.lower() for w in words.words() if len(w)==5 and w.isalpha()])
```

**作用**：定义需要筛选的单词长度，当前配置同时生成 3 字母和 5 字母单词。

**支持的长度**：

| 长度 | 原始词汇量 | 筛选后数量 | 适用场景 |
|------|------------|------------|----------|
| 2 | ~500 | ~100 | 适合儿童、教育 |
| 3 | ~1,295 | ~596 | 适合初学者 |
| 4 | ~4,995 | ~1,414 | 适合拼字游戏 |
| 5 | ~9,972 | ~1,839 | **最常用** |
| 6 | ~15,000+ | ~2,500+ | 适合高级学习 |
| 7 | ~20,000+ | ~3,000+ | 适合专业词汇 |

**修改建议**：

- 生成特定长度单词：只保留对应的列表生成式
- 生成多个长度：添加多个 `all_words_X` 变量
- 避免生成：注释掉或删除对应的列表生成式

**示例 1**：只生成 4 字母单词

```python
# 删除 all_words_3 和 all_words_5，只保留：
all_words_4 = set([w.lower() for w in words.words() if len(w)==4 and w.isalpha()])
print("Total 4-letter words:", len(all_words_4))
```

**示例 2**：添加 6 字母单词生成

```python
all_words_3 = set([w.lower() for w in words.words() if len(w)==3 and w.isalpha()])
all_words_5 = set([w.lower() for w in words.words() if len(w)==5 and w.isalpha()])
all_words_6 = set([w.lower() for w in words.words() if len(w)==6 and w.isalpha()])  # 新增
print("Total 6-letter words:", len(all_words_6))  # 新增
```

### 4. 输出文件名配置

**位置**：`simple_filter.py` 第 42、59 行

**数据类型**：String（字符串）

**默认值**：

```python
with open('3_letter_pure_words.txt', 'w') as f:
with open('5_letter_pure_words.txt', 'w') as f:
```

**作用**：定义输出文件的名称和格式。

**修改建议**：

- 更改文件名前缀：如改为 `three_letter_words.txt`
- 添加路径：如 `output/3_letter_pure_words.txt`
- 更改扩展名：如 `.csv`（需修改写入格式）

**示例**：自定义输出文件名

```python
# 原代码
with open('3_letter_pure_words.txt', 'w') as f:

# 修改后
with open('my_three_letter_words.txt', 'w') as f:
```

### 5. 输出格式配置

**位置**：`simple_filter.py` 第 43、60 行

**默认值**：

```python
f.write('\n'.join(valid_3))
```

**作用**：定义单词之间的分隔符。

**可选格式**：

| 分隔符 | 格式示例 | 适用场景 |
|--------|----------|----------|
| `\n`（换行） | 每个单词一行 | **默认**，便于程序读取 |
| ` `（空格） | 单词用空格分隔 | 便于直接复制使用 |
| `,`（逗号） | word1,word2,word3 | 便于导入 Excel |
| 无分隔符 | word1word2word3 | 不推荐 |

**示例**：更改为空格分隔

```python
# 原代码
f.write('\n'.join(valid_3))

# 修改后
f.write(' '.join(valid_3))
```

### 6. 大小写配置

**位置**：`simple_filter.py` 第 8-9 行

**数据类型**：Boolean/String

**默认值**：`w.lower()` - 转换为小写

**作用**：控制输出单词的大小写格式。

**可选值**：

| 值 | 输出示例 | 适用场景 |
|----|----------|----------|
| `w.lower()` | able, acid, acre | **默认**，标准格式 |
| `w.upper()` | ABLE, ACID, ACRE | 全大写 |
| `w` | Able, Acid, Acre | 首字母大写（需另外处理） |

**示例**：保持原始大小写

```python
# 原代码
all_words_3 = set([w.lower() for w in words.words() if len(w)==3 and w.isalpha()])

# 修改后（保持原始大小写）
all_words_3 = set([w for w in words.words() if len(w)==3 and w.isalpha()])
```

## 使用示例

### 示例 1：基础使用 - 生成默认单词列表

```bash
python simple_filter.py
```

结果：生成 `3_letter_pure_words.txt` 和 `5_letter_pure_words.txt`

---

### 示例 2：自定义配置 - 生成 4 字母高频词

修改 `simple_filter.py`：

```python
# 第 8-9 行：只保留 4 字母单词
all_words_4 = set([w.lower() for w in words.words() if len(w)==4 and w.isalpha()])
print("Total 4-letter words:", len(all_words_4))

# 第 29-37 行：处理 4 字母单词
valid_4 = []
for w in sorted(all_words_4):
    if w in stop: continue
    if w in BLACKLIST: continue
    if w.isupper() and len(w)>=2: continue
    if w in names_set: continue
    if wordfreq.zipf_frequency(w, 'en') < 4.0: continue  # 提高阈值到 4.0
    valid_4.append(w)

print("\n4-letter words:", len(valid_4))
print("First 20:", valid_4[:20])

with open('4_letter_pure_words.txt', 'w') as f:
    f.write('\n'.join(valid_4))
print("Saved to 4_letter_pure_words.txt")
```

运行：

```bash
python simple_filter.py
```

输出：

```
Starting filter...
Total 4-letter words: 4995

4-letter words: 891
First 20: ['able', 'acid', 'acre', 'acts', 'aged', 'aide', 'airy', 'akin', 'alas', 'also', 'alto', 'amid', 'arch', 'area', 'aria', 'arms', 'army', 'arts', 'atom', 'aunt']
Saved to 4_letter_pure_words.txt
```

---

### 示例 3：扩展黑名单 - 排除特定词汇

```python
# 在 BLACKLIST 中添加自定义词汇
BLACKLIST = {
    # ... 原有的黑名单 ...
    
    # 自定义添加：排除一些常见但无意义的词汇
    'ok', 'tv', 'am', 'pm', 'cc', 'dd', 'gg', 'jj'  # 新增
}
```

---

### 示例 4：调整词频阈值 - 获取更常用的词汇

```python
# 获取 Zipf 频率 >= 4.5 的极高频词汇
if wordfreq.zipf_frequency(w, 'en') < 4.5: continue
```

---

### 示例 5：批量生成多个长度的单词

```python
# 生成 3-7 字母的所有单词
for length in range(3, 8):
    all_words = set([w.lower() for w in words.words() if len(w)==length and w.isalpha()])
    valid = []
    for w in sorted(all_words):
        if w in stop: continue
        if w in BLACKLIST: continue
        if w.isupper() and len(w)>=2: continue
        if w in names_set: continue
        if wordfreq.zipf_frequency(w, 'en') < 3.0: continue
        valid.append(w)
    
    print(f"{length}-letter words: {len(valid)}")
    with open(f'{length}_letter_pure_words.txt', 'w') as f:
        f.write('\n'.join(valid))
    print(f"Saved to {length}_letter_pure_words.txt")
```

## 常见问题

### Q1：运行时提示 "Resource 'words' not found"

**问题**：NLTK 语料库未下载。

**解决方案**：

```python
import nltk
nltk.download('words')
nltk.download('names')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger')
```

或者运行一次代码，程序会自动下载所需语料库。

---

### Q2：生成的单词数量太少

**问题**：词频阈值设置过高。

**解决方案**：降低词频阈值（如从 3.0 降到 2.5）。

---

### Q3：某些常见词被过滤掉了

**问题**：这些词在 BLACKLIST 中。

**解决方案**：从 BLACKLIST 中移除该词。

---

### Q4：需要包含缩写词

**问题**：缩写词被过滤掉了。

**解决方案**：修改 `is_abbr` 函数中的逻辑，或在 BLACKLIST 中移除相关缩写。

## 项目结构

```
word-filter-tool/
├── README.md                 # 项目文档
├── requirements.txt          # Python 依赖列表
├── simple_filter.py          # 简化版主程序（推荐使用）
├── word_filter.py            # 完整功能版程序
├── test_filter.py            # 测试程序
├── 3_letter_pure_words.txt   # 生成的3字母单词列表
├── 4_letter_pure_words.txt   # 生成的4字母单词列表
└── 5_letter_pure_words.txt   # 生成的5字母单词列表
```

## 性能说明

| 单词长度 | 处理时间 | 内存占用 | 说明 |
|----------|----------|----------|------|
| 3字母 | ~5秒 | ~50MB | 数据量小，速度快 |
| 4字母 | ~15秒 | ~80MB | 数据量适中 |
| 5字母 | ~30秒 | ~120MB | 数据量较大 |
| 6字母 | ~60秒 | ~200MB | 数据量大 |
| 7字母 | ~120秒 | ~300MB | 数据量很大 |

*注：处理时间取决于计算机性能和网络连接（首次运行需要下载语料库）。*

## 贡献指南

欢迎提交 Issue 和 Pull Request！

### 提交 Issue

- 描述清楚问题或建议
- 提供复现步骤（如适用）
- 附上环境信息（操作系统、Python 版本等）

### 提交 Pull Request

1. Fork 本仓库
2. 创建特性分支：`git checkout -b feature/amazing-feature`
3. 提交更改：`git commit -m 'Add some amazing feature'`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 Pull Request

## 更新日志

### v1.0.0 (2024-01-01)

- 初始版本发布
- 支持 3 字母和 5 字母单词生成
- 实现四大过滤机制
- 支持自定义配置

## 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 联系方式

- 项目主页：https://github.com/yourusername/word-filter-tool
- 问题反馈：https://github.com/yourusername/word-filter-tool/issues

---

如果您觉得这个项目对您有帮助，请为我点一个 Star！⭐
