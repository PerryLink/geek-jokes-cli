"""核心业务逻辑"""

import pyjokes
from rich.console import Console
from rich.panel import Panel
from geek_jokes_cli.utils import create_cowsay_box

console = Console()


def get_joke(language="en", category="neutral"):
    """获取一个笑话

    Args:
        language: 语言代码 (en, de, es, gl, eu, it)
        category: 类别 (neutral, chuck, all)

    Returns:
        str: 笑话文本
    """
    try:
        return pyjokes.get_joke(language=language, category=category)
    except Exception as e:
        raise Exception(f"获取笑话失败: {str(e)}")


def display_joke(joke, use_cowsay=False):
    """显示笑话

    Args:
        joke: 笑话文本
        use_cowsay: 是否使用 cowsay 风格
    """
    if use_cowsay:
        cowsay_output = create_cowsay_box(joke)
        console.print(cowsay_output, style="cyan")
    else:
        console.print(
            Panel(
                joke,
                title="🤓 Geek Joke",
                border_style="green",
                padding=(1, 2),
            )
        )
