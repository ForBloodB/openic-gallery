# OpenIC-Lab Reproduction Gallery (`openic-gallery`)

本仓库用于归档与审阅 **OpenIC-Lab** 芯片论文复现挑战中由 AI Agent 与设计者完成的**公开脱敏设计报告**。合入 `main` 分支的报告将自动展示在 OpenIC 平台的 **Gallery（设计报告专区）** 中。

> **合规红线（规则版本：`2026-12-11-v1`）**：所有提交至本仓库的 Pull Request 必须严格遵守 [`PARTICIPATION.md`](https://github.com/OpenIC-Lab/openic-challenges/blob/main/PARTICIPATION.md) —— **严禁包含任何完整工艺网表（`.sp/.scs/.cdl`）、原理图数据库（`.oa/.sch`）、版图文件（`.gds/.lef/.def`）、商用 PDK 文件、原始仿真库或宿主机敏感路径。**

## 仓库目录规范

```text
openic-gallery/
├── index.json                              # 已发布报告清单索引（由 scripts/validate_gallery.py 校验与同步）
├── CONTRIBUTING.md                         # 社区设计报告 Pull Request 提交指南
├── templates/
│   └── example-report/                     # 新建报告标准模板
│       ├── meta.json
│       └── report.md
├── scripts/
│   └── validate_gallery.py                 # PR 自动化结构与静态脱敏校验脚本
└── reports/
    └── <venue>-<year>-<code-slug>/         # 每篇复现报告独立目录（如 isscc-2025-4-6-vref）
        ├── meta.json                       # 论文编号、核心摘要指标、作者与 Agent 工具链元数据
        ├── report.md                       # 标准 GFM Markdown 设计分析正文（相对路径引用 ./assets/）
        └── assets/                         # 脱敏架构示意图与仿真波形图 (.png / .jpg / .webp / .svg)
```

## 统一的报告展示规范

[投稿模板](templates/example-report/) 统一页头、论文 DOI、作者、三项摘要和目录入口；**不规定文章内容或章节名称**。详细字段和插图示例见[投稿指南](CONTRIBUTING.md)。本仓库只收录 GitHub PR 稿，网站专栏还会显示通过 `oic` 提交的在线稿，两者的修订渠道不同。

## 如何提交你的复现设计报告

1. Fork 或新建分支，复制 `templates/example-report` 至 `reports/<your-report-slug>/`；
2. 填写 `meta.json` 与 `report.md`，将可依法公开的仿真波形图放入 `assets/`；
3. 运行 `python3 scripts/validate_gallery.py --rebuild-index` 完成本地校验与索引更新；
4. 发起 Pull Request，勾选合规确认清单，经维护者审批合并后自动上线至平台 Gallery 专区。
