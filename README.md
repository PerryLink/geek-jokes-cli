# 🤓 geek-jokes-cli

> A fun command-line tool that brings geek jokes to programmers, making coding more enjoyable!

> 一个有趣的命令行工具,为程序员提供极客笑话,让编码更轻松!

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-Apache%202.0-green.svg)](https://opensource.org/licenses/Apache-2.0)
[![Poetry](https://img.shields.io/badge/poetry-managed-blue.svg)](https://python-poetry.org/)

---

## ✨ Features | 核心特性

- 🎯 **Simple & Easy** - Get jokes with a single command | 简单易用 - 一行命令即可获取笑话
- 🌍 **Multi-language Support** - Supports English, German, Spanish, and more | 多语言支持 - 支持英语、德语、西班牙语等
- 🎨 **Beautiful Output** - Colorful terminal output with rich library | 美化输出 - 使用 rich 库提供彩色终端输出
- 🐮 **Cowsay Style** - Optional ASCII art bubble dialog | Cowsay 风格 - 可选的气泡对话框效果
- ⚡ **Lightweight & Fast** - Based on pyjokes library, instant response | 轻量快速 - 基于 pyjokes 库,响应迅速

---

## 📦 Installation | 安装

```bash
# Install via pip | 使用 pip 安装
pip install git+https://github.com/PerryLink/geek-jokes-cli.git

# Or use Poetry | 或使用 Poetry
poetry add git+https://github.com/PerryLink/geek-jokes-cli.git
```

---

## 🚀 Quick Start | 快速开始

### Basic Usage | 基础用法

```bash
# Display a random joke | 显示一个随机笑话
geek-jokes

# Use cowsay style | 使用 cowsay 风格显示
geek-jokes --cowsay

# Display multiple jokes | 显示多个笑话
geek-jokes --count 5
```

### Advanced Options | 高级选项

```bash
# Specify language | 指定语言
geek-jokes --lang en

# Specify category | 指定类别
geek-jokes --category chuck

# Combine options | 组合使用
geek-jokes --lang en --category neutral --cowsay
```

### Command Line Options | 命令行选项

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--lang` | `-l` | Joke language (en/de/es/gl/eu/it) | en |
| `--category` | `-c` | Joke category (neutral/chuck/all) | neutral |
| `--cowsay` | - | Use cowsay style display | False |
| `--count` | `-n` | Number of jokes to display | 1 |
| `--version` | - | Show version information | - |
| `--help` | - | Show help message | - |

---

## 📖 Usage Guide | 使用指南

### Use Cases | 使用场景

- **During Compilation** - Relax with a joke while waiting | 代码编译时 - 在等待编译时看个笑话放松一下
- **Shell Startup** - Add to `.bashrc` or `.zshrc` for daily surprises | Shell 启动脚本 - 添加到启动脚本,每次打开终端都有惊喜
- **CI/CD Easter Egg** - Celebrate successful builds | CI/CD 彩蛋 - 在构建成功后显示一个笑话庆祝
- **Break Reminder** - Schedule periodic jokes | 休息提醒 - 定时运行,提醒自己该休息了

### Example: Add to Shell Startup | 示例: 添加到 Shell 启动脚本

```bash
# Add to ~/.bashrc or ~/.zshrc | 添加到 ~/.bashrc 或 ~/.zshrc
geek-jokes --cowsay
```

### Output Preview | 效果预览

**Standard Output | 标准输出:**
```
╭─────────────── 🤓 Geek Joke ───────────────╮
│                                             │
│  There are 10 types of people in the       │
│  world: those who understand binary and    │
│  those who don't.                           │
│                                             │
╰─────────────────────────────────────────────╯
```

**Cowsay Style | Cowsay 风格:**
```
 _________________________________________
| There are 10 types of people in the    |
| world: those who understand binary and |
| those who don't.                        |
 -----------------------------------------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```

---

## 📁 Project Structure | 项目结构

```
geek-jokes-cli/
├── .github/
│   └── workflows/          # CI/CD configuration | CI/CD 配置
│       ├── test.yml        # Automated testing | 自动化测试
│       └── publish.yml     # PyPI publishing | PyPI 发布
├── src/
│   └── geek_jokes_cli/     # Source code | 源代码
│       ├── __init__.py     # Package initialization | 包初始化
│       ├── __main__.py     # Module entry point | 模块入口
│       ├── cli.py          # CLI command definitions | CLI 命令定义
│       ├── core.py         # Core business logic | 核心业务逻辑
│       └── utils.py        # Utility functions | 工具函数
├── tests/                  # Test files | 测试文件
├── LICENSE                 # Apache 2.0 License | Apache 2.0 许可证
├── README.md               # Project documentation | 项目文档
├── CONTRIBUTING.md         # Contribution guide | 贡献指南
├── CHANGELOG.md            # Version changelog | 版本更新日志
└── pyproject.toml          # Poetry configuration | Poetry 配置
```

---

## 🛠️ Tech Stack | 技术栈

### Core Dependencies | 核心依赖
- **Python 3.10+** - Programming language | 编程语言
- **Click 8.1+** - CLI framework | CLI 框架
- **pyjokes 0.6+** - Joke data source | 笑话数据源
- **rich 13.0+** - Terminal beautification | 终端美化

### Development Tools | 开发工具
- **Poetry** - Dependency management | 依赖管理
- **pytest** - Unit testing | 单元测试
- **black** - Code formatting | 代码格式化
- **flake8** - Code style checking | 代码风格检查

---

## 🤝 Contributing | 贡献

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

欢迎贡献! 请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

---

## 📄 License | 许可证

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

本项目采用 Apache License 2.0 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

Copyright 2026 PerryLink (novelnexusai@outlook.com)

---

## 🙏 Acknowledgments | 致谢

- [pyjokes](https://github.com/pyjokes/pyjokes) - Providing joke data | 提供笑话数据
- [rich](https://github.com/Textualize/rich) - Terminal beautification | 美化终端输出
- [click](https://github.com/pallets/click) - CLI framework | CLI 框架

---

## 📮 Contact | 联系方式

- **GitHub**: [@PerryLink](https://github.com/PerryLink)
- **Email**: novelnexusai@outlook.com
- **Issues**: [GitHub Issues](https://github.com/PerryLink/geek-jokes-cli/issues)

---

**Enjoy coding, stay happy!** 🚀

**享受编码,保持快乐!** 🚀
