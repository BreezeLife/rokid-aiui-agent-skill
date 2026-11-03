# 提审功能核对记录

日期：2026-11-04（Asia/Shanghai）  
源码 revision：`4721ab9`
对象：`skills/rokid-aiui-agent/assets/focus-timer-agent/`（AIUI 0.17.0）

## 状态图

```text
源码/逻辑 PASS ──→ AIX/模拟器 PASS* ──→ Studio BLOCKED ──→ 真机 BLOCKED ──→ 平台未执行
       │                 │                    │                 │
       └── 自动化与静态证据 ┘                    └── 需要账号/设备/现场录制 ┘
```

`*` AIX 与模拟器结论沿用已有本地记录；本次没有新的现场录屏或 Studio 会话，因此不扩展为真机证据。

## 功能核对

| 功能/交互 | 代码与自动化 | Studio/模拟器 | 真机 | 结论 |
| --- | --- | --- | --- | --- |
| 单 Page、全部声明资源、0.17.0 结构 | PASS | 未执行 | 未执行 | PASS（源码层） |
| 默认 600 秒、1–3600 秒边界、标签长度 | PASS | 未执行 | 未执行 | PASS（逻辑层） |
| 开始、暂停、继续、完成、重新开始、重置 | PASS | 已有 AIX 记录 | 未执行 | 本地 PASS；设备 BLOCKED |
| 绝对截止时间、隐藏/显示、卸载清理 | PASS | 未执行 | 未执行 | PASS（逻辑层） |
| 触控按钮与状态反馈 | PASS | 已有点击记录 | 未执行 | 模拟器记录；设备 BLOCKED |
| 焦点与 blur 样式 | PASS（绑定/契约） | 未取得认证 Studio 证据 | 未执行 | BLOCKED（宿主层） |
| 点头（nod） | PASS（事件路径） | 未执行 | 未执行 | BLOCKED |
| Enter / GlobalHook | PASS（事件路径） | 宿主传递未证 | 未执行 | BLOCKED |
| 返回/重新打开 Page | 由 Agent Host 路由 | 未执行 | 未执行 | BLOCKED |
| 语音设置或修改时长 | 由 Agent Host 新 Page 路由 | 未执行 | 未执行 | BLOCKED |
| 错误输入与恢复 | PASS | 已有诊断记录 | 未执行 | 本地/诊断 PASS；设备 BLOCKED |

## 提审资料

本次没有可验证的新现场截图或原始操作录屏，因此不能上传或声称已准备真实演示素材。现有浏览器/AIX 截图和 HyperFrames 产物必须继续标注其证据层；它们不替代 Studio 或真机采集。正式资料仍需：真实运行截图、完整原始录屏、`provenance.json`、权限用途、复现步骤和源码 revision 绑定。

具体采集动作见 [`docs/submission-capture-plan.zh-CN.md`](../../../docs/submission-capture-plan.zh-CN.md)。

## 遗留问题

1. 使用认证 AIUI Studio 导入同一 revision，验证 `_current`、`_blank`、焦点、返回和语音重新路由。
2. 在目标 Rokid Glasses 上验证 nod、触控、语音、焦点切换、返回、异常恢复和显示效果，并保存原始录屏。
3. 复核当前地区提审表单字段与媒体限制，再决定是否上传；本次未执行平台提交。

本报告确认源码功能覆盖情况，但不授予 `Release-ready` 或平台审核通过结论。
