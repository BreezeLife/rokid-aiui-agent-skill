# ROKID AIUI 提审交付验收清单

这份清单用于一次实际提审交付。它记录可复核的源码、模拟器、AIUI Studio、真机和平台状态，不把计划或本地通过结果写成已提审。

## 状态图

```text
源码检查 ──→ 模拟器/AIX ──→ AIUI Studio ──→ Rokid Glasses 真机 ──→ 平台提审
   PASS          PASS              BLOCKED             BLOCKED              未执行
    │             │                  │                   │                    │
    └─────── 只能证明当前层 ────────┴───────────────────┴────────────────────┘
```

每个项目只能使用 `PASS`、`FAIL`、`BLOCKED` 或有理由的 `N/A`。没有实际执行条件时写 `BLOCKED`，不能用截图、预览 HTML 或单元测试代替 Studio/真机证据。

## 交付记录

复制本表到项目交付目录的 `submission.md`，把占位值替换为实际结果。

| 层级 | 必查内容 | 结果 | 证据/命令 | 时间、环境、revision |
| --- | --- | --- | --- | --- |
| 代码 | `app.json` 页面、资源、权限、版本与入口一致 | `BLOCKED` | `validate_aiui_project.py` | |
| 逻辑 | 正常、边界、异常恢复、生命周期与返回流程 | `BLOCKED` | 测试日志/审计报告 | |
| 模拟器/AIX | 预览、焦点、触控和状态切换 | `BLOCKED` | AIX 命令、预览记录 | |
| AIUI Studio | 登录后导入同一源码并完成 Web simulation | `BLOCKED` | Studio 录屏/截图 | |
| 真机 | 语音、触控、焦点、返回、异常与显示 | `BLOCKED` | 设备型号/固件/原始录屏 | |
| 平台 | 表单复核、保存版本、正式提交 | `未执行` | 平台回执（如有） | |

## 提审资料门槛

- [ ] Agent 名称、描述、开场语和分类来自实际实现，字符限制已按当前 Studio 页面复核。
- [ ] 每项权限写明真实用途、数据流、拒绝后的恢复行为；未知内容保留 `UNKNOWN`。
- [ ] `media/exports/` 只放最终选定的 3–5 个预览文件，至少一张 JPG/PNG 和一段 MP4，视频不超过 60 秒。
- [ ] 截图和录屏来自真实运行界面；原始文件、`provenance.json`、可编辑视频工程和技术报告放在导入根之外。
- [ ] 不添加外框、片头、字幕、Agent 名称或额外解释；如果是截图剪辑，资料中明确标为剪辑，不称为连续录屏。
- [ ] 已运行 `check_submission_media.py`，并目视检查最终文件的开头、操作、结果、恢复和结尾。
- [ ] 每份媒体记录源码 revision、AIUI runtime、页面/目标、采集时间、尺寸、动作、证据层和 SHA-256。

技术媒体检查 `PASS` 只证明文件格式和元数据满足检查器规则，不代表功能、Studio、真机或平台审核通过。

## 最终复核

```text
[ ] 代码/逻辑测试通过
[ ] 模拟器或 AIX 结果已记录
[ ] Studio 结果已单独记录，未执行则 BLOCKED
[ ] 真机结果已单独记录，未执行则 BLOCKED
[ ] 截图、原始录屏、来源清单和提审文案齐全
[ ] GitHub 提交包含源码和可公开的提审资料，敏感原件留在仓库外
[ ] 平台上传/提交获得明确授权后再执行
```

官方要求、媒体制作和权限说明见 [`submission-preparation.md`](../skills/rokid-aiui-agent/references/submission-preparation.md) 与 [`submission-media.md`](../skills/rokid-aiui-agent/references/submission-media.md)。
