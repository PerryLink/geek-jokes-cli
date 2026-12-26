# 🚀 快速开始指南

## 1. 安装依赖

确保你已经安装了 Python 3.10+ 和 Poetry。

### 安装 Poetry (如果还没有安装)

```bash
# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -

# macOS/Linux
curl -sSL https://install.python-poetry.org | python3 -
```

### 安装项目依赖

```bash
cd ./
poetry install
```

## 2. 本地运行

### 方式 1: 使用 Poetry

```bash
poetry run geek-jokes
poetry run geek-jokes --cowsay
poetry run geek-jokes --lang en --category neutral
```

### 方式 2: 激活虚拟环境

```bash
poetry shell
geek-jokes
geek-jokes --cowsay
```

### 方式 3: 作为 Python 模块运行

```bash
poetry run python -m geek_jokes_cli
```

## 3. 运行测试

```bash
# 运行所有测试
poetry run pytest

# 运行测试并显示详细信息
poetry run pytest -v

# 运行测试并显示覆盖率
poetry run pytest --cov=geek_jokes_cli
```

## 4. 代码格式化

```bash
# 格式化代码
poetry run black src/geek_jokes_cli

# 检查代码风格
poetry run flake8 src/geek_jokes_cli --max-line-length=100
```

## 5. 构建和发布

### 构建包

```bash
poetry build
```

这会在 `dist/` 目录下生成 `.whl` 和 `.tar.gz` 文件。

### 本地安装测试

```bash
pip install dist/geek_jokes_cli-0.1.0-py3-none-any.whl
geek-jokes --help
```

### 发布到 PyPI

```bash
# 发布到 Test PyPI (测试用)
poetry config repositories.testpypi https://test.pypi.org/legacy/
poetry publish -r testpypi

# 发布到正式 PyPI
poetry publish
```

## 6. 使用示例

### 基础用法

```bash
# 显示一个随机笑话
geek-jokes

# 使用 cowsay 风格
geek-jokes --cowsay

# 显示 5 个笑话
geek-jokes --count 5
```

### 指定语言和类别

```bash
# 英语笑话
geek-jokes --lang en

# Chuck Norris 笑话
geek-jokes --category chuck

# 组合使用
geek-jokes --lang en --category neutral --cowsay
```

### 查看帮助

```bash
geek-jokes --help
geek-jokes --version
```

## 7. 集成到 Shell 启动脚本

### Bash (~/.bashrc)

```bash
# 每次打开终端显示一个笑话
if command -v geek-jokes &> /dev/null; then
    geek-jokes --cowsay
fi
```

### Zsh (~/.zshrc)

```bash
# 每次打开终端显示一个笑话
if (( $+commands[geek-jokes] )); then
    geek-jokes --cowsay
fi
```

### PowerShell ($PROFILE)

```powershell
# 每次打开 PowerShell 显示一个笑话
if (Get-Command geek-jokes -ErrorAction SilentlyContinue) {
    geek-jokes --cowsay
}
```

## 8. 故障排除

### 问题: 找不到 geek-jokes 命令

**解决方案:**
```bash
# 确保已安装
poetry install

# 或者使用完整路径
poetry run geek-jokes
```

### 问题: 导入错误

**解决方案:**
```bash
# 重新安装依赖
poetry install --no-cache

# 或者清理并重新安装
rm -rf .venv
poetry install
```

### 问题: 测试失败

**解决方案:**
```bash
# 确保所有依赖已安装
poetry install --with dev

# 运行测试查看详细错误
poetry run pytest -v
```

## 9. 开发工作流

```bash
# 1. 克隆仓库
git clone https://github.com/PerryLink/geek-jokes-cli.git
cd geek-jokes-cli

# 2. 安装依赖
poetry install

# 3. 创建新分支
git checkout -b feature/my-feature

# 4. 进行修改
# ... 编辑代码 ...

# 5. 运行测试
poetry run pytest

# 6. 格式化代码
poetry run black src/geek_jokes_cli

# 7. 提交更改
git add .
git commit -m "Add my feature"

# 8. 推送并创建 PR
git push origin feature/my-feature
```

## 10. 下一步

- 阅读 [README.md](README.md) 了解更多功能
- 查看 [Creative.txt](Creative.txt) 了解项目设计思路
- 贡献代码: 提交 Issue 或 Pull Request
- 分享给朋友,让更多人享受极客笑话!

---

**祝你使用愉快!** 🤓
