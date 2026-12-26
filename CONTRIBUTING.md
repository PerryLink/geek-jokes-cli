# Contributing to geek-jokes-cli | 贡献指南

Thank you for your interest in geek-jokes-cli! | 感谢你对 geek-jokes-cli 的关注!

---

## Project Status | 项目状态

This is currently a **personal project** maintained by PerryLink ([@PerryLink](https://github.com/PerryLink)). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

这是一个由 PerryLink ([@PerryLink](https://github.com/PerryLink)) 维护的**个人项目**。虽然欢迎贡献,但请注意这个项目主要由一个人开发和维护。

---

## How to Report Issues | 如何报告问题

If you encounter a bug or have a feature request, please create an issue on GitHub:

如果你遇到 bug 或有功能建议,请在 GitHub 上创建一个 issue:

1. **Search existing issues** - Check if the issue has already been reported | 搜索现有 issues - 检查问题是否已被报告
2. **Create a new issue** - Use a clear and descriptive title | 创建新 issue - 使用清晰的标题
3. **Provide details** - Include the following information | 提供详细信息 - 包含以下内容:
   - Clear description of the issue | 问题的清晰描述
   - Steps to reproduce | 重现步骤
   - Expected vs actual behavior | 预期行为 vs 实际行为
   - Environment information (OS, Python version, etc.) | 环境信息 (操作系统、Python 版本等)
   - Error logs or screenshots if applicable | 错误日志或截图 (如适用)

---

## Development Environment Setup | 开发环境搭建

### Prerequisites | 前置要求

- Python 3.10 or higher | Python 3.10 或更高版本
- Poetry (for dependency management) | Poetry (用于依赖管理)
- Git

### Setup Steps | 搭建步骤

1. **Fork and clone the repository | Fork 并克隆仓库**

```bash
git clone https://github.com/PerryLink/geek-jokes-cli.git
cd geek-jokes-cli
```

2. **Install Poetry (if not already installed) | 安装 Poetry (如果尚未安装)**

```bash
# Linux/macOS
curl -sSL https://install.python-poetry.org | python3 -

# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

3. **Install dependencies | 安装依赖**

```bash
poetry install
```

4. **Activate virtual environment | 激活虚拟环境**

```bash
poetry shell
```

5. **Verify installation | 验证安装**

```bash
# Run the CLI | 运行 CLI
poetry run geek-jokes

# Run tests | 运行测试
poetry run pytest
```

---

## Code Standards | 代码规范

This project follows **PEP 8** style guidelines for Python code.

本项目遵循 Python 代码的 **PEP 8** 风格指南。

### Code Formatting | 代码格式化

We use **Black** for automatic code formatting:

我们使用 **Black** 进行自动代码格式化:

```bash
# Format code | 格式化代码
poetry run black src/geek_jokes_cli

# Check formatting | 检查格式
poetry run black --check src/geek_jokes_cli
```

### Code Linting | 代码检查

We use **Flake8** for code linting:

我们使用 **Flake8** 进行代码检查:

```bash
# Run linter | 运行检查
poetry run flake8 src/geek_jokes_cli --max-line-length=100
```

### Key Guidelines | 关键准则

- Maximum line length: 100 characters | 最大行长度: 100 字符
- Use 4 spaces for indentation (no tabs) | 使用 4 个空格缩进 (不使用制表符)
- Use meaningful variable and function names | 使用有意义的变量和函数名
- Add docstrings for functions and classes | 为函数和类添加文档字符串
- Write clear comments for complex logic | 为复杂逻辑编写清晰的注释

---

## Testing | 测试

All new features and bug fixes should include tests.

所有新功能和 bug 修复都应包含测试。

### Running Tests | 运行测试

```bash
# Run all tests | 运行所有测试
poetry run pytest

# Run with verbose output | 运行并显示详细输出
poetry run pytest -v

# Run with coverage report | 运行并显示覆盖率报告
poetry run pytest --cov=geek_jokes_cli
```

### Writing Tests | 编写测试

- Place test files in the `tests/` directory | 将测试文件放在 `tests/` 目录
- Name test files with `test_` prefix | 测试文件以 `test_` 开头
- Name test functions with `test_` prefix | 测试函数以 `test_` 开头
- Use descriptive test names | 使用描述性的测试名称

Example | 示例:

```python
def test_get_joke_returns_string():
    """Test that get_joke returns a string"""
    joke = get_joke()
    assert isinstance(joke, str)
    assert len(joke) > 0
```

---

## Pull Request Process | 提交 Pull Request 流程

1. **Create a new branch | 创建新分支**

```bash
git checkout -b feature/your-feature-name
# or | 或
git checkout -b fix/your-bug-fix
```

2. **Make your changes | 进行修改**
   - Follow code standards | 遵循代码规范
   - Add tests for new features | 为新功能添加测试
   - Update documentation if needed | 如需要更新文档

3. **Run tests and linting | 运行测试和检查**

```bash
poetry run pytest
poetry run black src/geek_jokes_cli
poetry run flake8 src/geek_jokes_cli --max-line-length=100
```

4. **Commit your changes | 提交更改**

Use clear and descriptive commit messages:

使用清晰的提交信息:

```bash
git add .
git commit -m "feat: add support for custom joke categories"
# or | 或
git commit -m "fix: resolve encoding issue on Windows"
```

Commit message prefixes | 提交信息前缀:
- `feat:` - New feature | 新功能
- `fix:` - Bug fix | Bug 修复
- `docs:` - Documentation changes | 文档更改
- `style:` - Code style changes (formatting) | 代码风格更改 (格式化)
- `refactor:` - Code refactoring | 代码重构
- `test:` - Test changes | 测试更改
- `chore:` - Build or tooling changes | 构建或工具更改

5. **Push to your fork | 推送到你的 fork**

```bash
git push origin feature/your-feature-name
```

6. **Create a Pull Request | 创建 Pull Request**
   - Go to the original repository on GitHub | 前往 GitHub 上的原始仓库
   - Click "New Pull Request" | 点击 "New Pull Request"
   - Select your branch | 选择你的分支
   - Provide a clear title and description | 提供清晰的标题和描述
   - Reference any related issues | 引用相关的 issues

---

## Code Review Process | 代码审查流程

As this is a personal project, code reviews will be conducted by the maintainer (PerryLink). Please be patient as reviews may take some time.

由于这是个人项目,代码审查将由维护者 (PerryLink) 进行。请耐心等待,审查可能需要一些时间。

What to expect | 预期内容:
- Feedback on code quality and style | 代码质量和风格的反馈
- Suggestions for improvements | 改进建议
- Requests for additional tests or documentation | 要求添加测试或文档

---

## Questions or Need Help? | 有问题或需要帮助?

If you have questions about contributing:

如果你对贡献有疑问:

- Check the [README.md](README.md) for project overview | 查看 [README.md](README.md) 了解项目概述
- Check the [QUICKSTART.md](QUICKSTART.md) for setup guide | 查看 [QUICKSTART.md](QUICKSTART.md) 了解设置指南
- Open an issue on GitHub | 在 GitHub 上创建 issue
- Contact the maintainer: novelnexusai@outlook.com | 联系维护者: novelnexusai@outlook.com

---

## License | 许可证

By contributing to this project, you agree that your contributions will be licensed under the Apache License 2.0.

通过为本项目贡献代码,你同意你的贡献将在 Apache License 2.0 下发布。

---

## Thank You! | 感谢!

Thank you for taking the time to contribute to geek-jokes-cli! Every contribution, no matter how small, is appreciated.

感谢你花时间为 geek-jokes-cli 做出贡献! 无论大小,每一个贡献都值得感谢。

---

**Maintainer | 维护者:** PerryLink ([@PerryLink](https://github.com/PerryLink))
**Contact | 联系方式:** novelnexusai@outlook.com
