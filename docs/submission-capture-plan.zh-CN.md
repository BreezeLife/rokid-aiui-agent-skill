# AIUI 提审真实采集计划

本计划只用于取得真实 Studio/真机证据。未完成的项目保持 `BLOCKED`，不得用浏览器预览、示意图或 HyperFrames 合成画面替代。

## 采集顺序

```text
固定源码 revision → Studio 导入 → _current 操作 → _blank 操作 → 真机操作 → 原始文件校验 → 更新 submission.md
```

## Studio 操作

1. 导入 `skills/rokid-aiui-agent/assets/focus-timer-agent/`，记录账号区域、Studio 版本、导入时间和源码 SHA-256。
2. 在 `_current` 运行默认 10 分钟：开始、暂停、继续、重置；分别截图初始、运行、暂停和重置状态。
3. 在 `_blank` 重复上述流程，确认完整状态、进度和全部按钮可见。
4. 发送“25 分集中”，确认 Host 传入 `durationSeconds: 1500` 并打开新 Page；发送“改成 10 分钟”，确认再次打开新 Page。
5. 输入 0、3601、非整数和超长标签，记录错误提示和恢复动作。
6. 记录焦点切换、返回、重新打开 Page、Enter/GlobalHook 和模拟器触控结果。

## 真机操作

使用目标 Rokid Glasses 记录型号、固件、AIUI 运行版本和采集时间。保留设备原始录屏，不添加外框、片头、字幕、名称或解释。

1. 语音设置 10 分钟和 25 分钟，确认显示的 Page 与时长一致。
2. 点头执行开始、暂停、继续、重新开始；触控板单击重复同样流程。
3. 在 `_current` 与 `_blank` 检查焦点、返回、重新打开和状态显示。
4. 执行非法时长、拒绝权限、快速重复操作和页面隐藏/恢复，记录恢复结果。
5. 保存一段完整原始操作录屏，覆盖开始、状态变化、异常恢复和结束；另保存核心状态截图。

## 证据记录

每个文件记录：相对路径、SHA-256、源码 revision、AIUI runtime、设备/固件、页面目标、动作、可见状态、采集工具、时间和证据层（`STUDIO` 或 `DEVICE`）。原始文件放在 Studio 导入根之外的 `media/originals/`，最终选定文件放在 `media/exports/`。

采集完成后运行：

```bash
python3 skills/rokid-aiui-agent/scripts/check_submission_media.py media/exports --json > verification/media-check.json
```

技术检查通过只说明文件可读取且格式符合规则；仍需人工检查画面内容，并把 Studio/真机结果写入 `submission.md`。
