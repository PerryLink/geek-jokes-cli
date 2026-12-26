# 📦 安装指南

## 系统要求

- **Python**: 3.10 或更高版本
- **操作系统**: Windows, macOS, Linux
- **包管理器**: pip 或 Poetry

## 安装方式

### 方式 1: 使用 pip (推荐用户)

这是最简单的安装方式,适合普通用户。

```bash
# 安装最新版本
pip install git+https://github.com/PerryLink/geek-jokes-cli.git

# 升级到最新版本
pip install --upgrade git+https://github.com/PerryLink/geek-jokes-cli.git
```

### 方式 2: 使用 Poetry (推荐开发者)

适合需要参与开发或修改代码的用户。

```bash
# 1. 克隆仓库
git clone https://github.com/PerryLink/geek-jokes-cli.git
cd geek-jokes-cli

# 2. 安装 Poetry (如果还没有)
curl -sSL https://install.python-poetry.org | python3 -

# 3. 安装依赖
poetry install

# 4. 运行
poetry run geek-jokes
```

### 方式 3: 从源码安装

适合想要使用最新开发版本的用户。

```bash
# 1. 克隆仓库
git clone https://github.com/PerryLink/geek-jokes-cli.git
cd geek-jokes-cli

# 2. 安装
pip install -e .

# 3. 运行
geek-jokes
```

## 验证安装

安装完成后,运行以下命令验证:

```bash
# 查看版本
geek-jokes --version

# 查看帮助
geek-jokes --help

# 运行测试
geek-jokes
```

如果看到笑话输出,说明安装成功!

## 卸载

### 使用 pip 卸载

```bash
pip uninstall geek-jokes-cli
```

### 使用 Poetry 卸载

```bash
# 在项目目录中
poetry env remove python
```

## 常见问题

### 问题 1: 找不到 geek-jokes 命令

**原因**: pip 安装路径不在 PATH 中

**解决方案**:

```bash
# 查找安装位置
pip show geek-jokes-cli

# 添加到 PATH (Linux/macOS)
export PATH="$HOME/.local/bin:$PATH"

# 添加到 PATH (Windows)
# 将 C:\Users\YourName\AppData\Local\Programs\Python\Python3X\Scripts 添加到系统 PATH
```

### 问题 2: 权限错误

**原因**: 没有管理员权限

**解决方案**:

```bash
# 使用 --user 标志安装到用户目录
pip install --user git+https://github.com/PerryLink/geek-jokes-cli.git
```

### 问题 3: Python 版本不兼容

**原因**: Python 版本低于 3.10

**解决方案**:

```bash
# 检查 Python 版本
python --version

# 升级 Python 或使用 pyenv 管理多个版本
pyenv install 3.11
pyenv global 3.11
```

### 问题 4: 依赖冲突

**原因**: 与其他包的依赖冲突

**解决方案**:

```bash
# 使用虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# 在虚拟环境中安装
pip install git+https://github.com/PerryLink/geek-jokes-cli.git
```

## 开发环境设置

如果你想参与开发,请按照以下步骤设置开发环境:

### 1. 克隆仓库

```bash
git clone https://github.com/PerryLink/geek-jokes-cli.git
cd geek-jokes-cli
```

### 2. 安装 Poetry

```bash
# Linux/macOS
curl -sSL https://install.python-poetry.org | python3 -

# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
```

### 3. 安装依赖

```bash
# 安装所有依赖 (包括开发依赖)
poetry install

# 只安装生产依赖
poetry install --no-dev
```

### 4. 激活虚拟环境

```bash
# 激活 Poetry 创建的虚拟环境
poetry shell

# 现在可以直接运行命令
geek-jokes
pytest
black src/
```

### 5. 配置 IDE

#### VS Code

创建 `.vscode/settings.json`:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python",
  "python.formatting.provider": "black",
  "python.linting.enabled": true,
  "python.linting.flake8Enabled": true,
  "python.testing.pytestEnabled": true
}
```

#### PyCharm

1. 打开项目
2. File → Settings → Project → Python Interpreter
3. 选择 Poetry 环境
4. 配置 Black 作为代码格式化工具

## 更新

### 更新到最新版本

```bash
# 使用 pip
pip install --upgrade git+https://github.com/PerryLink/geek-jokes-cli.git

# 使用 Poetry (开发环境)
cd geek-jokes-cli
git pull
poetry install
```

### 查看更新日志

查看 [CHANGELOG.md](CHANGELOG.md) 了解每个版本的更新内容。

## 系统特定说明

### Windows

```bash
# 使用 PowerShell 或 Git Bash
pip install git+https://github.com/PerryLink/geek-jokes-cli.git

# 如果遇到编码问题,设置环境变量
$env:PYTHONIOENCODING="utf-8"
```

### macOS

```bash
# 使用 Homebrew 安装 Python
brew install python@3.11

# 安装 geek-jokes-cli
pip3 install git+https://github.com/PerryLink/geek-jokes-cli.git
```

### Linux

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip
pip3 install git+https://github.com/PerryLink/geek-jokes-cli.git

# Fedora/RHEL
sudo dnf install python3 python3-pip
pip3 install git+https://github.com/PerryLink/geek-jokes-cli.git

# Arch Linux
sudo pacman -S python python-pip
pip install git+https://github.com/PerryLink/geek-jokes-cli.git
```

## 获取帮助

如果遇到安装问题:

1. 查看 [README.md](README.md)
2. 查看 [QUICKSTART.md](QUICKSTART.md)
3. 搜索 [GitHub Issues](https://github.com/PerryLink/geek-jokes-cli/issues)
4. 创建新的 Issue 描述你的问题

---

**祝你安装顺利!** 🎉
