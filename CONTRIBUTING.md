# Contribution guide for code-study

感谢你愿意为 code-study 贡献！以下为快速上手与贡献规范，帮助我们保持一致性并让维护者更易合并你的改动。

## 快速上手
1. Fork 本仓库并创建你的分支：`git checkout -b feat/your-feature`
2. 安装依赖（若有）：`pip install -r requirements.txt`
3. 运行示例或测试确保一切正常。

## 分支与提交信息
- 分支命名：`feat/xxx`, `fix/xxx`, `docs/xxx`。
- 提交信息遵循简短前缀，如 `feat:` `fix:` `docs:` `test:`。
- 描述写清楚“做了什么”和“为什么做”。

## Pull Request 模板要求
- 关联 issue（若有关联）。
- 说明变更点、如何在本地测试、是否有破坏性改动。
- 若是功能或 bug 修复，请包含最小复现步骤或示例代码。

## 代码风格与测试
- 使用 Python 3.8+ 语法。
- 推荐使用 black/flake8（可选）。
- 欢迎添加单元测试，使用 pytest。

## 社区守则
请尊重他人、保持礼貌、避免人身攻击。违规行为将被维护者处理。

## 响应期
我会尽量在 3-7 个工作日内对新的 issue/PR 做出初步回应；如果长时间无人响应，可在 discussions/issue 中 @ 提醒维护者。
