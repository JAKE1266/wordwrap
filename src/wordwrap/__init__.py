"""wordwrap —— 零依赖的按显示宽度换行命令行工具(内核为同系列 cjktable)。

::

    from wordwrap import wrap_text

    print(wrap_text("hello 中文 world", columns=10))
"""

__version__ = "1.0.0"

from wordwrap.cli import wrap_text

__all__ = ["wrap_text", "__version__"]
