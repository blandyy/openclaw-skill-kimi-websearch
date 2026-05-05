# Kimi Web Search Skill

使用 Kimi AI (Moonshot) 进行联网搜索的 OpenClaw 技能。通过 Kimi 提供的 web search API 实现联网搜索功能。

## 功能特性

- 🔍 基于 Kimi AI 的联网搜索功能
- 🌐 支持实时网络信息检索
- 💬 自然语言查询接口
- ⚡ 使用 `kimi-k2-turbo-preview` 模型
- 🛠️ 内置 `$web_search` 工具

## 项目结构

```
openclaw-skill-kimi-websearch/
├── SKILL.md              # 技能定义文件
├── README.md             # 项目说明文档
└── scripts/
    └── search.py         # 搜索脚本
```

## 安装配置

### 环境要求

- Python 3.7+
- OpenAI Python 客户端库
- Click 命令行工具库

### 依赖安装

```bash
pip install openai click
```

或者使用 requirements.txt（如果需要）：

```bash
pip install -r requirements.txt
```

### 环境变量配置

需要设置 `MOONSHOT_API_KEY` 环境变量：

**Windows (PowerShell):**
```powershell
$env:MOONSHOT_API_KEY="your-api-key-here"
```

**Windows (CMD):**
```cmd
set MOONSHOT_API_KEY=your-api-key-here
```

**Linux / macOS:**
```bash
export MOONSHOT_API_KEY="your-api-key-here"
```

## 使用方法

### 命令行使用

```bash
python scripts/search.py --text "<搜索查询>"
```

### 示例

```bash
# 搜索今天的新闻
python scripts/search.py --text "今天新闻top10列表"

# 搜索技术信息
python scripts/search.py --text "Python 最新版本特性"

# 搜索实时信息
python scripts/search.py --text "2026年人工智能发展趋势"
```

## 工作原理

1. 脚本通过 OpenAI 客户端连接到 Moonshot API (`https://api.moonshot.cn/v1`)
2. 使用 `kimi-k2-turbo-preview` 模型进行对话
3. 调用内置的 `$web_search` 工具进行联网搜索
4. 将搜索结果追加到对话上下文中
5. 返回最终的搜索结果和总结

## 配置参数

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `model` | `kimi-k2-turbo-preview` | 使用的模型名称 |
| `temperature` | `0.6` | 温度参数，控制输出随机性 |
| `max_tokens` | `32768` | 最大生成 token 数 |

## 获取 API Key

访问 [Moonshot AI 平台](https://platform.moonshot.cn/) 注册并获取 API Key。
