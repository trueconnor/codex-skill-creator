# Codex Skill Creator · 个人优化版

用于在 Codex 中创建、评估和迭代技能。这里保存的是 2026-12-04 的优化定稿版，2026-12-11 整理为跨设备安装仓库；不是 A/B 实验中生成的 reader-maker 读物技能。

本版基于 Anthropic skill-creator 材料适配 Codex，包含技能编写流程、有技能/基线对照、评分与审阅页面，以及通过 Codex CLI 进行描述评估和优化的工具。它不是 OpenAI 或 Anthropic 官方发布的新版本。

## 在另一台电脑安装

先让该电脑的 Git 能访问此私有仓库（使用你的 GitHub 账号登录或配置 SSH），然后执行：

```sh
git clone https://github.com/trueconnor/codex-skill-creator.git
cd codex-skill-creator
```

Windows：

```powershell
python install.py
```

macOS / Linux：

```sh
python3 install.py
```

安装脚本只使用 Python 标准库，要求 Python 3.10+。它先核对 `skill-creator.zip` 中技能文件的 SHA-256，再解包到 `$CODEX_HOME/skills/skill-creator`；未设置 CODEX_HOME 时使用用户主目录下的 `.codex/skills/skill-creator`。目标已存在会停止，不覆盖现有版本，也不会修改 `.system/skill-creator`。

已有同名用户技能时，先将旧目录备份到 skills 目录之外，再安装。更新前先执行 `git pull --ff-only`。可用 `python install.py --dest <完整目标目录>` 指定安装位置；脚本会打印安装后的 SKILL.md 路径。

也可以在已登录 GitHub 的浏览器下载整个仓库 ZIP，解压后在其中运行安装器，无需 Git。仓库内的技能 ZIP 会保留全部目录层级；请勿将 ZIP 内的文件全部平铺到同一目录。

## 在 Codex 中调用

安装后，在下一轮对话中提供安装脚本打印的路径，例如：

> 请读取并使用这个 SKILL.md，为我创建或改进技能。使用此个人优化版，而不是系统同名版本。

系统内置版本也可能叫 skill-creator；本仓库保留定稿文件原样，不猜测同名技能的优先级。明确指定完整路径可避免混淆。不要把仓库根目录当成技能目录，真正的入口是安装后的 `skill-creator/SKILL.md`。

## 运行辅助工具

核心指令可直接阅读。结构校验与打包脚本需要 PyYAML：

```sh
python -m pip install -r requirements.txt
python -m zipfile -e skill-creator.zip .
python skill-creator/scripts/quick_validate.py skill-creator
```

macOS 可将上述 `python` 换为 `python3`。如需运行 `run_eval.py`、`run_loop.py` 或 `improve_description.py`，还需已安装并登录的 Codex CLI，且 `codex` 在 PATH 中；这些流程会调用模型并消耗相应额度。离线整理和安装本身不调用模型。

## 版本与验证边界

- `skill-creator.zip`：18 个原样保存的定稿文件，带完整目录层级。
- `SHA256SUMS.json`：定稿文件清单；安装时自动核对。
- `PROVENANCE.md`：来源、适配说明与已知验证边界。
- `install.py`：本次新增的跨平台复制安装器，不覆盖已有技能。

既有定稿记录报告 12 组 Python 检查、6 组页面脚本检查、6 个 CLI 帮助入口及结构校验通过。真实 Codex CLI 评估结果仍未确定；未做 Mac 实机验收。上述历史记录不等于本次重新执行，也不承诺自动触发率或跨设备效果。详见 PROVENANCE.md。

原许可保留于 ZIP 内的 `skill-creator/LICENSE.txt`。本仓库仅包含技能和安装资料，不包含原始对话、个人资料包或 A/B 读物成品。
