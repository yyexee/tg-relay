<p align="center">
  <a href="https://yyexee.github.io/tg-relay/"><img src="docs/assets/banner.svg" alt="tg-relay" width="100%"></a>
</p>

<p align="center"><a href="https://yyexee.github.io/tg-relay/"><b>⬆ 使用文档 · Docs</b></a></p>

<div align="center">

# tg-relay · 群消息转发框架（Telegram / QQ / Discord / Line）

**Group message forwarding framework** — 一个 Python 转发框架：把消息在 Telegram、QQ、Discord、Line 之间互通，配置化路由、账号/群组映射、插件扩展。

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.7%2B-blue)](setup.py)
[![keyword](https://img.shields.io/badge/keyword-tg--relay-7c3aed?style=flat-square)](https://github.com/yyexee/tg-relay)

</div>

---

## 它是什么

一个**群消息转发框架**：把不同 IM 平台（Telegram / QQ / Discord / Line）的群消息互相转发。
配置化：`config.yaml` 里声明账号、群组与转发规则；`unified_message_relay` → `tg_relay` 包，插件式适配器。

- **多平台**：Telegram / QQ / Discord / Line
- **配置化路由**：账号、群组、转发规则
- **插件式**：各平台 adapter
- **Python 3.7+**，`pip install -e .`

## 快速开始

```bash
git clone https://github.com/yyexee/tg-relay
cd tg-relay

pip install -r requirements.txt
python -m tg_relay      # 或看 setup.py 的入口脚本
```

## 目录

| 路径 | 作用 |
|---|---|
| `tg_relay/` | 核心包（adapter / 路由 / 配置） |
| `config.yaml` | 配置示例 |
| `docs/` | 文档 |
| `Installation/` | 安装说明 |

## 常见问题

**tg-relay 是什么？** — 群消息转发框架：Telegram / QQ / Discord / Line 互通。

**怎么配置？** — 改 `config.yaml` 后运行。

## 许可

MIT，见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。
