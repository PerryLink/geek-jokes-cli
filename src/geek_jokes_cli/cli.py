"""CLI 命令定义"""

import click
from geek_jokes_cli.core import get_joke, display_joke


@click.command()
@click.option(
    "--lang",
    "-l",
    type=click.Choice(["en", "de", "es", "gl", "eu", "it"]),
    default="en",
    help="笑话语言 (默认: en)",
)
@click.option(
    "--category",
    "-c",
    type=click.Choice(["neutral", "chuck", "all"]),
    default="neutral",
    help="笑话类别 (默认: neutral)",
)
@click.option(
    "--cowsay",
    is_flag=True,
    help="使用 cowsay 风格显示",
)
@click.option(
    "--count",
    "-n",
    type=click.IntRange(min=1),
    default=1,
    help="显示笑话数量 (默认: 1)",
)
@click.version_option()
def main(lang, category, cowsay, count):
    """geek-jokes-cli - 为程序员提供极客笑话 🤓"""
    try:
        for _ in range(count):
            joke = get_joke(lang, category)
            display_joke(joke, cowsay)
            if count > 1:
                click.echo()  # 多个笑话之间添加空行
    except Exception as e:
        click.secho(f"❌ 错误: {str(e)}", fg="red", err=True)
        raise click.Abort()


if __name__ == "__main__":
    main()
