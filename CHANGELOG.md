# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- 按显示宽度换行:中文按 2 列计、组合/零宽字符跟随基字符永不拆开、
  超宽单词硬切、显式换行保留、新行行首空格丢弃(内核 cjktable wrap)
- `--columns` 宽度控制;`--json` 结构化输出;文件或标准输入
- 内嵌 cjktable 0.2.0 排版内核(私有化依赖),安装后无需额外依赖
- 10 个 CLI 端到端测试(内核 wrap 的 54 测试见 cjktable 仓库);
  GitHub Actions 构建真实 wheel 后于三系统 × 三 Python 版本 CI

### 修复
- CLI 标准流统一 UTF-8,旧编码控制台(如英文 Windows 的 cp1252)下中文输出不再崩溃

### 改进
- CI 构建真实 wheel 并离线安装,在仓库外运行已安装冒烟与全部测试;新增 cp1252 控制台回归测试
- sdist 包含更新日志与测试文件
