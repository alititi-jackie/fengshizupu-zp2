#!/usr/bin/env python3
"""Build this collection using the versioned family template."""
import os

from collection_site import OUT, footer, head, header, main
from family_ui import FAB, FAB_SCRIPT


def write_404():
    """Write the shared family 404 page into the generated site."""
    html = head(
        "未找到该页面 · 冯氏族谱",
        "这一页不存在或已经移动。回到本站首页重新查找，或前往冯氏族谱主站。",
        path="/404.html",
    )
    html = html.replace(
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="robots" content="noindex">',
        1,
    )
    html += header("")
    html += """<main>
<h1>未找到该页面</h1>
<p>这一页不存在，可能已经移动，或者地址写错了。</p>
<p><a href="/">回到本站首页</a> · <a href="https://fengshizupu.com/">前往冯氏族谱主站</a></p>
</main>
"""
    html += FAB
    html += '\n<script src="/assets/site.js?v=2"></script>\n'
    html += FAB_SCRIPT
    html += footer()
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == '__main__':
    status = main()
    if status == 0:
        write_404()
    raise SystemExit(status)
