# Codex 会话统计

每轮正常结束后，点击该条回复下方的 **更多操作（···）→ 钩子统计信息（Hook stats）**，在「运行记录」里展开 **已完成 · Stop · 插件**，即可看到一行文字。

> 本轮输出 10.7 tok/s · 会话累计 410 token · 会话缓存命中 27.5%

- **本轮输出**取最终回复的正文 token 数，除以该条回复从开始到完成的秒数。
- **会话累计**取 Codex 报告的会话总 token 数，包含输入与输出。
- **会话缓存命中**取会话累计缓存读取 token 数，除以会话累计输入 token 数。

本地插件需要 Python 3 和支持 Stop hook 的 Codex。它只读 hook 指定的会话记录，返回一行文字给 Codex。缺少对应数据的字段显示为「—」。

## 本地安装

在本仓库目录运行：

```sh
codex plugin marketplace add .
codex plugin add codex-turn-stats@codex-turn-stats-local
```

在桌面端「设置 → Hooks」审核并信任「会话统计」的 Stop hook。在新聊天中完成一轮后即可查看。

## 卸载

```sh
codex plugin remove codex-turn-stats@codex-turn-stats-local
codex plugin marketplace remove codex-turn-stats-local
```
