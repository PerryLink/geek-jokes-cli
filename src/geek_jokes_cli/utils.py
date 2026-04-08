"""工具函数"""


def create_cowsay_box(text):
    """创建 cowsay 风格的气泡对话框

    Args:
        text: 要显示的文本

    Returns:
        str: cowsay 风格的输出
    """
    lines = text.split("\n")
    max_length = max(len(line) for line in lines)

    # 构建气泡框
    bubble = []
    bubble.append(" " + "_" * (max_length + 2))

    for line in lines:
        padding = " " * (max_length - len(line))
        bubble.append(f"| {line}{padding} |")

    bubble.append(" " + "-" * (max_length + 2))

    # 添加 ASCII 艺术角色
    bubble.append("        \\   ^__^")
    bubble.append("         \\  (oo)\\_______")
    bubble.append("            (__)\\       )\\/\\")
    bubble.append("                ||----w |")
    bubble.append("                ||     ||")

    return "\n".join(bubble)
