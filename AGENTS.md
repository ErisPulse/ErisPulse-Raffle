# ErisPulse-Raffle 开发事项

你必须遵守以下规则：

## 协议与兼容
- 1. 模块经入口点组 `erispulse.module` 注册：`Raffle = Raffle:Main`（BaseModule 子类）；注册名即 `sdk.module.get()` 参数
- 2. 通用抽奖模块：群聊报名、开奖、广播通知；Dashboard 可视化管理视图为可选增强——Dashboard 缺席时静默降级，不阻塞加载、不崩溃框架
- 3. 视图资产在 `Raffle/templates/`（view.html/js/css），随包分发（setuptools package-data）；加载时 `register_view`、卸载时 `unregister_view` 成对出现
- 4. 回复格式按平台能力选择（Html/Markdown/Text 逐级回落）；回复模板存于配置 `reply_templates`，默认值合并只补缺键，不覆盖用户自定义
- 5. 兼容优先：已发布的命令名、存储键（`raffle:settings` 等）与对外服务签名不得破坏；框架为软依赖，不声明 ErisPulse 硬依赖；类属性须声明 `min_sdk_version`，地板按实际使用的 SDK API 推断

## 代码与测试
- 6. 公共方法完整 docstring（:param/:return/:raises）与类型标注；注释只写客观事实，不写设计缘由与历史叙事
- 7. 修 bug 先有红测试；测试离线运行，禁止真实网络请求与读取用户 config；异常路径与正常路径同等对待
- 8. 行为参数（超时/冷却/人数上限）集中定义，不散落硬编码；事件处理器注册与注销成对出现

## 文档与发布
- 9. 用户可感知变更更新 CHANGELOG（净差异，不记过程）；版本号三处一致：pyproject.toml、包内 `__version__`、CHANGELOG
- 10. README 简洁事实式；发布走 GitHub Release 触发 PyPI；用法示例只走 sdk 门面，不展示绕过抽象的直接 import

## 提交信息
- 11. 一行主题：Conventional Commits 类型前缀 + 中文概述；禁括号副标题、禁过程状态注记；细节归 CHANGELOG