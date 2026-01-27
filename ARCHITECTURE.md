# 🏗️ 架构设计文档

## 项目概述

`geek-jokes-cli` 是一个轻量级的命令行工具,为程序员提供极客笑话。项目采用模块化设计,易于扩展和维护。

## 技术栈

### 核心依赖
- **Python 3.8+**: 主要编程语言
- **Click 8.1+**: CLI 框架,处理命令行参数
- **pyjokes 0.6+**: 笑话数据源
- **rich 13.0+**: 终端美化输出

### 开发依赖
- **pytest 7.0+**: 单元测试框架
- **black 23.0+**: 代码格式化
- **flake8 6.0+**: 代码风格检查
- **Poetry**: 依赖管理和打包

## 项目结构

```
geek-jokes-cli/
├── .github/
│   └── workflows/          # CI/CD 配置
│       ├── test.yml        # 自动化测试
│       └── publish.yml     # PyPI 发布
├── src/
│   └── geek_jokes_cli/     # 源代码包
│       ├── __init__.py     # 包初始化,版本信息
│       ├── __main__.py     # 模块入口点
│       ├── cli.py          # CLI 命令定义
│       ├── core.py         # 核心业务逻辑
│       └── utils.py        # 工具函数
├── tests/                  # 测试文件
│   ├── __init__.py
│   └── test_core.py
├── .gitignore
├── LICENSE                 # MIT 许可证
├── README.md              # 项目文档
├── QUICKSTART.md          # 快速开始指南
├── CONTRIBUTING.md        # 贡献指南
├── CHANGELOG.md           # 更新日志
├── TODO.md                # 待办事项
├── ARCHITECTURE.md        # 本文档
└── pyproject.toml         # Poetry 配置
```

## 模块设计

### 1. cli.py - CLI 接口层

**职责:**
- 定义命令行接口
- 解析和验证用户输入
- 调用核心业务逻辑
- 处理顶层异常

**主要函数:**
```python
@click.command()
def main(lang, category, cowsay, count):
    """CLI 入口点"""
```

**设计原则:**
- 保持简洁,只处理 CLI 相关逻辑
- 使用 Click 装饰器定义参数
- 友好的错误提示

### 2. core.py - 核心业务层

**职责:**
- 获取笑话数据
- 格式化笑话输出
- 显示笑话到终端

**主要函数:**
```python
def get_joke(language, category):
    """从 pyjokes 获取笑话"""

def display_joke(joke, use_cowsay):
    """显示笑话到终端"""
```

**设计原则:**
- 单一职责,每个函数只做一件事
- 可测试性,易于编写单元测试
- 异常处理,提供清晰的错误信息

### 3. utils.py - 工具函数层

**职责:**
- 提供通用工具函数
- ASCII 艺术生成
- 文本处理

**主要函数:**
```python
def create_cowsay_box(text):
    """创建 cowsay 风格的气泡对话框"""
```

**设计原则:**
- 纯函数,无副作用
- 可复用性高
- 独立测试

## 数据流

```
用户输入
    ↓
cli.py (参数解析)
    ↓
core.py (获取笑话)
    ↓
pyjokes.get_joke()
    ↓
core.py (格式化)
    ↓
utils.py (cowsay 风格)
    ↓
rich.console (美化输出)
    ↓
终端显示
```

## 错误处理策略

### 1. 输入验证
- Click 自动验证参数类型和选项
- 无效输入会显示帮助信息

### 2. 运行时错误
- 捕获 pyjokes 异常
- 使用 rich 显示友好的错误消息
- 避免显示原始 traceback

### 3. 异常传播
```python
try:
    joke = get_joke(lang, category)
except Exception as e:
    click.secho(f"❌ 错误: {str(e)}", fg="red", err=True)
    raise click.Abort()
```

## 测试策略

### 单元测试
- 测试核心函数的正确性
- 使用 pytest 框架
- 覆盖主要功能路径

### 集成测试 (未来)
- 测试 CLI 命令的端到端流程
- 使用 Click 的 CliRunner

### 测试覆盖率目标
- 当前: ~70%
- 目标: 90%+

## 性能考虑

### 启动速度
- 延迟导入非必需模块
- 最小化依赖

### 内存使用
- 流式处理,不缓存大量数据
- 及时释放资源

### 响应时间
- pyjokes 是本地库,无网络延迟
- 输出格式化开销极小

## 扩展性设计

### 1. 插件系统 (未来)
```python
# 支持自定义笑话源
class JokeProvider:
    def get_joke(self, **kwargs):
        pass
```

### 2. 配置文件支持 (未来)
```yaml
# ~/.geek-jokes.yaml
default_language: en
default_category: neutral
cowsay_enabled: true
```

### 3. 自定义笑话库 (未来)
```python
# 支持用户添加自己的笑话
jokes_db = load_custom_jokes()
```

## 安全考虑

### 1. 输入验证
- Click 提供类型安全
- 限制参数选项范围

### 2. 依赖安全
- 定期更新依赖
- 使用 Poetry 锁定版本

### 3. 代码安全
- 无文件系统操作
- 无网络请求
- 无敏感数据处理

## 发布流程

### 1. 版本管理
- 遵循语义化版本 (SemVer)
- 更新 `__init__.py` 中的版本号
- 更新 `pyproject.toml` 中的版本号

### 2. 自动化发布
```yaml
# .github/workflows/publish.yml
on:
  release:
    types: [published]
```

### 3. 发布检查清单
- [ ] 运行所有测试
- [ ] 更新 CHANGELOG.md
- [ ] 更新版本号
- [ ] 创建 Git tag
- [ ] GitHub Actions 自动发布到 PyPI

## 依赖关系图

```
geek-jokes-cli
├── click (CLI 框架)
├── pyjokes (笑话数据)
└── rich (终端美化)
    └── 无外部依赖
```

## 未来架构改进

### 1. 异步支持
- 支持异步获取笑话 (如果添加网络数据源)
- 使用 asyncio

### 2. 缓存层
- 添加本地缓存
- 减少重复请求

### 3. 数据库支持
- 存储用户收藏的笑话
- SQLite 轻量级方案

### 4. API 服务
- 提供 HTTP API
- 使用 FastAPI 框架

## 贡献指南

查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何贡献代码。

## 许可证

MIT License - 查看 [LICENSE](LICENSE) 文件

---

**文档版本:** 1.0.0
**最后更新:** 2026-03-04
**维护者:** geek-jokes-cli 团队
