# ⏱️ TimeMind-AI

<div align="center">

**🌍 [简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-1.0.0-orange.svg)](https://github.com/gitstq/TimeMind-AI/releases)
[![Zero Dependencies](https://img.shields.io/badge/Zero-Dependencies-brightgreen.svg)]()

*轻量级AI时间追踪与智能生产力分析引擎*

</div>

---

## 简体中文

### 🎉 项目介绍

**TimeMind-AI** 是一款专为开发者设计的轻量级AI驱动时间追踪工具。它完全基于Python标准库实现，零依赖、开箱即用，帮助您轻松追踪工作时间、分析生产力模式，并通过AI智能洞察优化工作效率。

**灵感来源**：现有时间追踪工具要么依赖复杂的外部库，要么缺乏智能分析能力。TimeMind-AI 填补了这一空白，提供纯Python、零依赖、AI增强的时间追踪体验。

**核心差异化亮点**：
- ✅ **零依赖** - 仅使用Python标准库，无需安装任何第三方包
- ✅ **AI智能分类** - 自动识别任务类别并推荐标签
- ✅ **自然语言输入** - 支持"2小时开发API"这样的自然语言
- ✅ **智能洞察** - AI分析您的时间使用模式并提供优化建议
- ✅ **TUI仪表板** - 美观的终端可视化界面
- ✅ **多格式导出** - 支持CSV、HTML、JSON格式报告

### ✨ 核心特性

| 特性 | 描述 | 状态 |
|------|------|------|
| 🎯 **AI智能分类** | 自动识别10+种任务类别 | ✅ |
| 📝 **自然语言输入** | 支持"2小时30分钟"等表达 | ✅ |
| 📊 **TUI仪表板** | 实时可视化时间分布 | ✅ |
| 🤖 **智能洞察** | AI分析生产力模式 | ✅ |
| 📈 **统计报告** | 多维度数据分析 | ✅ |
| 📤 **多格式导出** | CSV/HTML/JSON | ✅ |
| 🍅 **番茄工作法** | 内置番茄钟支持 | ✅ |
| 🔒 **本地存储** | 数据完全本地保存 | ✅ |

### 🚀 快速开始

#### 环境要求
- Python 3.8 或更高版本
- 支持的操作系统：Linux、macOS、Windows

#### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/TimeMind-AI.git
cd TimeMind-AI

# 直接运行（无需安装依赖）
python3 timemind.py

# 或安装到系统
pip install -e .
```

#### 基本使用

```bash
# 开始追踪任务
timemind start "开发API接口"

# 自然语言输入
timemind start "2小时 编写技术文档"

# 停止当前追踪
timemind stop

# 手动添加记录
timemind add "团队会议" 60 --category meeting

# 查看状态
timemind status

# 显示仪表板
timemind dashboard

# AI智能洞察
timemind insights

# 导出报告
timemind export --format html
```

### 📖 详细使用指南

#### 命令列表

| 命令 | 描述 | 示例 |
|------|------|------|
| `start` | 开始追踪任务 | `timemind start "开发功能"` |
| `stop` | 停止当前追踪 | `timemind stop` |
| `add` | 手动添加记录 | `timemind add "会议" 60` |
| `status` | 查看当前状态 | `timemind status` |
| `list` | 列出最近记录 | `timemind list --days 7` |
| `stats` | 显示统计信息 | `timemind stats` |
| `dashboard` | TUI仪表板 | `timemind dashboard` |
| `insights` | AI智能洞察 | `timemind insights` |
| `export` | 导出报告 | `timemind export --format html` |

#### AI智能分类类别

- 💻 **coding** - 编程开发
- 📅 **meeting** - 会议讨论
- 📚 **learning** - 学习研究
- ✍️ **writing** - 写作文档
- 🎨 **design** - 设计工作
- 📋 **planning** - 计划规划
- 🧪 **testing** - 测试验证
- 🚀 **deployment** - 部署发布
- 💬 **communication** - 沟通交流
- ☕ **break** - 休息放松

### 💡 设计思路与迭代规划

#### 技术选型原因
- **纯Python标准库**：确保零依赖、跨平台兼容性
- **JSON数据存储**：人类可读、易于备份和迁移
- **ANSI颜色代码**：无需外部库即可实现美观TUI

#### 后续功能迭代计划
- [ ] 云端同步功能（可选）
- [ ] 团队协作支持
- [ ] 更多AI分析维度
- [ ] 插件系统
- [ ] Web界面

### 📦 打包与部署

```bash
# 创建可执行文件
pip install pyinstaller
pyinstaller --onefile timemind.py

# 运行测试
python3 -m pytest tests/
```

### 🤝 贡献指南

欢迎提交Issue和Pull Request！请遵循以下规范：
- 使用Angular提交规范
- 添加适当的测试用例
- 更新相关文档

### 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 繁體中文

### 🎉 專案介紹

**TimeMind-AI** 是一款專為開發者設計的輕量級AI驅動時間追蹤工具。它完全基於Python標準庫實現，零依賴、開箱即用，幫助您輕鬆追蹤工作時間、分析生產力模式，並透過AI智能洞察優化工作效率。

**核心差異化亮點**：
- ✅ **零依賴** - 僅使用Python標準庫
- ✅ **AI智能分類** - 自動識別任務類別
- ✅ **自然語言輸入** - 支援口語化時間表達
- ✅ **智能洞察** - AI分析時間使用模式
- ✅ **TUI儀表板** - 美觀的終端視覺化
- ✅ **多格式匯出** - CSV/HTML/JSON

### ✨ 核心特性

- 🎯 AI智能任務分類（10+類別）
- 📝 自然語言時間輸入
- 📊 互動式TUI儀表板
- 🤖 AI生產力洞察
- 📈 多維度統計報告
- 📤 多格式資料匯出
- 🍅 番茄工作法整合
- 🔒 本地資料儲存

### 🚀 快速開始

```bash
# 克隆倉庫
git clone https://github.com/gitstq/TimeMind-AI.git
cd TimeMind-AI

# 直接執行
python3 timemind.py start "開發API"

# 或安裝到系統
pip install -e .
timemind start "開發API"
```

### 📖 使用指南

```bash
# 開始追蹤
timemind start "開發功能"

# 自然語言輸入
timemind start "2小時 編寫文件"

# 停止追蹤
timemind stop

# 查看儀表板
timemind dashboard

# AI洞察
timemind insights

# 匯出報告
timemind export --format html
```

### 📄 開源協議

[MIT License](LICENSE)

---

## English

### 🎉 Project Introduction

**TimeMind-AI** is a lightweight AI-powered time tracking tool designed for developers. Built entirely with Python's standard library, it features zero dependencies and works out of the box, helping you easily track work hours, analyze productivity patterns, and optimize efficiency through AI-powered insights.

**Key Differentiators**:
- ✅ **Zero Dependencies** - Uses only Python standard library
- ✅ **AI Smart Categorization** - Auto-identifies task categories
- ✅ **Natural Language Input** - Supports expressions like "2 hours"
- ✅ **Smart Insights** - AI analyzes your time usage patterns
- ✅ **TUI Dashboard** - Beautiful terminal visualization
- ✅ **Multi-format Export** - CSV/HTML/JSON reports

### ✨ Core Features

| Feature | Description | Status |
|---------|-------------|--------|
| 🎯 **AI Categorization** | Auto-identifies 10+ task categories | ✅ |
| 📝 **Natural Language** | Supports "2 hours 30 minutes" | ✅ |
| 📊 **TUI Dashboard** | Real-time visualization | ✅ |
| 🤖 **Smart Insights** | AI productivity analysis | ✅ |
| 📈 **Statistics** | Multi-dimensional analytics | ✅ |
| 📤 **Export** | CSV/HTML/JSON formats | ✅ |
| 🍅 **Pomodoro** | Built-in timer support | ✅ |
| 🔒 **Local Storage** | Data stays on your machine | ✅ |

### 🚀 Quick Start

#### Requirements
- Python 3.8+
- OS: Linux, macOS, Windows

#### Installation

```bash
# Clone repository
git clone https://github.com/gitstq/TimeMind-AI.git
cd TimeMind-AI

# Run directly
python3 timemind.py

# Or install to system
pip install -e .
```

#### Basic Usage

```bash
# Start tracking
timemind start "Developing API"

# Natural language input
timemind start "2 hours writing documentation"

# Stop tracking
timemind stop

# Add manual entry
timemind add "Team meeting" 60 --category meeting

# View dashboard
timemind dashboard

# AI insights
timemind insights

# Export report
timemind export --format html
```

### 📖 Detailed Usage

#### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `start` | Start tracking | `timemind start "Coding"` |
| `stop` | Stop tracking | `timemind stop` |
| `add` | Add manual entry | `timemind add "Meeting" 60` |
| `status` | View status | `timemind status` |
| `list` | List entries | `timemind list` |
| `stats` | Show statistics | `timemind stats` |
| `dashboard` | TUI dashboard | `timemind dashboard` |
| `insights` | AI insights | `timemind insights` |
| `export` | Export report | `timemind export --format html` |

### 💡 Design Philosophy

#### Why Zero Dependencies?
- **Simplicity**: No complex dependency management
- **Portability**: Runs anywhere Python runs
- **Reliability**: No external breaking changes
- **Speed**: No installation overhead

#### Roadmap
- [ ] Cloud sync (optional)
- [ ] Team collaboration
- [ ] Advanced AI analytics
- [ ] Plugin system
- [ ] Web interface

### 🤝 Contributing

Contributions welcome! Please follow:
- Angular commit conventions
- Add appropriate tests
- Update documentation

### 📄 License

[MIT License](LICENSE)

---

<div align="center">

**Made with ❤️ by TimeMind AI Team**

⭐ Star us on GitHub if you find this useful!

</div>
