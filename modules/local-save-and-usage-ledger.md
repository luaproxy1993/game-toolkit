# 本地存档与用量账本 · Local save & usage ledger

## 适用场景
面向玩家的 AI 游戏平台（Card2Game），要求**免登录、免注册、形态最简洁**，同时控制平台方承担的模型成本。

## 本地轻存档
- 主页「我的作品」：玩家在网页里生成或导入的游戏、游玩进度自动存浏览器 `IndexedDB`（比 `localStorage` 能装更大的包和图片）。
- 每部作品提供一键导出 / 导入轻存档（Card2Game 为 `.c2g.json`），方便备份或换设备续玩。
- 发布短链时服务端返回编辑钥匙（edit token），存在本机「我的作品」里，之后原地更新。

## 静默真实用量账本
- 每个访客默认带体验额度（Card2Game：DeepSeek ¥5 + PixVerse $5），不弹窗、不要求领取。
- 服务端按 DeepSeek 实际返回的 `usage` token 扣人民币余额，按 PixVerse 成功生成次数扣美元余额。
- 页面角落只放一个克制的余额标签，点开是「真实用量账单」明细。
- 服务端加全站每日封顶总闸兜底（可用环境变量调整）。免登录下清缓存会重置访客身份，总闸负责防刷。

## 额度用完后的交接
- 额度耗尽返回 `402` 时才提示，给两条路：
  1. 填自己的 API Key（BYOK）继续网页游玩；
  2. 改用本地 CodeAgent（Claude Code / Codex / Cursor 等）+ CLI，用玩家自己的额度做满血作品，再推送上传。
- 上传口：`POST /api/games` 上传 `GamePackage` JSON 得到短链，带编辑钥匙 `PUT /api/games/<id>` 原地更新；仓库提供给 CodeAgent 读的 `SKILL.md` 和零依赖推送脚本。

## 相关
- [Card2Game 模板](../templates/narrative-and-card.md#card2game)
