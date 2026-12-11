# 来源与版本说明

本仓库的 `skill-creator.zip` 原样保存本地 `editions/codex-final/skill-creator` 的 2026-12-04 定稿，共 18 个文件；2026-12-11 新增仓库说明、安装器和哈希清单。该版本曾作为 reader-skill A 组指定的 creator；不是 A 组最终制作出来的 reader-maker 技能，也不是 B 组使用的 Codex 官方备份版。

上游材料为 Anthropic 的 skill-creator，相关来源目录为 https://github.com/anthropics/skills/tree/main/skills/skill-creator 。这是来源指引，不代表本地材料与该链接当前版本相同；本仓库未确认上游提交号。原 Apache 2.0 许可完整保留。

本地适配包含 Codex 工作流程与 CLI 调用、评估输出处理、跨平台路径及 UTF-8 处理、评分汇总与审阅页面等调整。定稿阶段 changes.json 列出 scripts/run_eval.py、run_loop.py、aggregate_benchmark.py、generate_report.py、quick_validate.py、package_skill.py、utils.py，以及 assets/eval_review.html 和 eval-viewer 下两份文件的修改；这是该阶段记录，不代表相对上游的完整历史差异。本次发布不进一步改变这些技能文件。

## 既有定稿验证记录

原记录状态：implementation-complete-live-cli-inconclusive。

- 12 组 Python 检查、6 组页面脚本检查、6 个 CLI 帮助入口通过。
- 技能结构校验通过，打包文件数 18，10 份对照页面文本核对通过。
- 两次获授权真实 CLI 尝试未得出确定结论：Windows 临时目录清理异常掩盖结果；随后仅针对清理逻辑修复，离线锁目录回归通过，没有再次调用模型。
- 未在 Mac 实机执行；该定稿记录未做浏览器视觉预览。

这些是历史记录中的结果，不是本次新测试成绩；不能声称自动触发优化已得到真实效果验证。SHA256SUMS.json 对应定稿记录中的 files 字段，可核对本次传输与安装是否保持一致。为避免传播个人会话和机器信息，本仓库不附原始运行日志或对话。
