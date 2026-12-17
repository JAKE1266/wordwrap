> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit wordwrap** — 本仓库保留为历史参考。

# wordwrap

> 零依赖的按显示宽度换行:中文按 2 列计,组合/零宽字符不拆开。
> 排版内核内嵌自同系列微库 [cjktable](https://github.com/JAKE1266/cjktable),安装即用。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0%20%28cjktable%20vendored%29-brightgreen)
![Tests](https://img.shields.io/badge/tests-10%20passing-success)

## ✨ 特性

- 🈶 **CJK 正确**:中文/全角按 2 列计宽,组合符号与零宽字符跟随基字符
- ✂️ **智能断行**:空白处优先断行;无空格(连续中文)按列宽硬切;超宽单词硬切
- 🚰 **管道友好**:文件缺省读标准输入;`--columns` 控制宽度;`--json` 结构化输出
- 🧩 **薄壳设计**:排版内核内嵌自 cjktable(54 测试),本仓库 CLI 10 个端到端测试
- 🔁 **生态联动**:`csvq | wordwrap`、`difftool | wordwrap` 均可管道串联

## 📦 安装

```bash
git clone https://github.com/JAKE1266/wordwrap.git
cd wordwrap
python -m wordwrap --help    # 克隆即用

pip install .                # 或安装为命令(获得 wordwrap 命令)
```

> 零依赖:同系列微库 [cjktable](https://github.com/JAKE1266/cjktable)(纯标准库实现)
> 已内嵌到 `wordwrap/_vendor/`,克隆即用、安装即用。

## 🚀 快速上手

```bash
wordwrap 文章.txt --columns 40
some_command | wordwrap --columns 30
wordwrap 文章.txt --columns 20 --json
```

### 效果预览

```
$ printf 'hello 中文 world,这是一段用于演示的文本' | wordwrap --columns 20
hello 中文
world,这是一段
用于演示的文本
```

## ❓ 常见问题

**Q: 中文为什么不会被切成两半?**
切分以「不可分割单元」为单位:基字符 + 其后跟随的组合/零宽符号被视为整体,
宽度合计后按列宽放置。

**Q: 显式换行会保留吗?**
会。`\n` 视为强制换行,空行也原样保留。

**Q: 想发布到 PyPI?**
`wordwrap` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
wordwrap/
├── .github/workflows/ci.yml   # CI:构建真实 wheel,三系统 × Python 3.9-3.13 离线安装验证
├── src/wordwrap/cli.py        # 命令行入口(薄壳)
├── src/wordwrap/_vendor/      # 内嵌的 cjktable 排版内核(随包安装,含许可证)
├── tests/                     # 10 个端到端测试 + 已安装冒烟脚本
└── pyproject.toml             # 零依赖
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--hard` 纯字符级硬切模式
- [ ] 首行缩进选项

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [namecase](https://github.com/JAKE1266/namecase) 命名风格转换 · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
