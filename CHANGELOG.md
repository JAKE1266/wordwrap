# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- 按显示宽度换行:中文按 2 列计、组合/零宽字符跟随基字符永不拆开、
  超宽单词硬切、显式换行保留、新行行首空格丢弃(内核 cjktable wrap)
- `--columns` 宽度控制;`--json` 结构化输出;文件或标准输入
- 9 个 CLI 端到端测试(内核 wrap 的 54 测试见 cjktable 仓库);
  GitHub Actions 三系统 × 三 Python 版本 CI
