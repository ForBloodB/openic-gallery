<p align="center">
  <a href="https://openic.tech">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-dark.png?v=2" />
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" />
      <img src="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" width="360" alt="OpenIC · 芯火燎原" />
    </picture>
  </a>
</p>

<h1 align="center">OpenIC 复现成果库</h1>

<p align="center">
  <strong>读懂一次复现，留下下一次可以借鉴的经验。</strong><br>
  芯片论文复现中的设计分析、验证波形、指标对照与过程记录。
</p>

<p align="center">
  <a href="https://openic.tech/archive"><strong>在线阅读 →</strong></a> &nbsp; · &nbsp;
  <a href="index.json"><strong>报告索引 →</strong></a> &nbsp; · &nbsp;
  <a href="CONTRIBUTING.md"><strong>提交你的记录 →</strong></a>
</p>

`openic-gallery` 归档设计者与 AI Agent 完成的**公开脱敏复现报告**。这里记录指标如何得到、与论文有哪些差距，以及下一步还需要验证什么。经审阅合入 `main` 的报告会同步展示到 [OpenIC 设计报告专区](https://openic.tech/archive)。

## 从三次复现开始阅读

<table>
  <tr>
    <td width="33%" valign="top">
      <sub>JSSC 2026 · 动态比较器</sub><br>
      <strong><a href="reports/jssc-2026-2821-dbsc-e/report.md">为什么放弃只差 6 ps 的结果？</a></strong><br><br>
      <a href="reports/jssc-2026-2821-dbsc-e/report.md">
        <img src="reports/jssc-2026-2821-dbsc-e/assets/fig-01.png" width="100%" alt="DBSC-E 比较器 R11 判决波形与前后仿延迟对照" />
      </a><br>
      <strong>37.41 fJ / 次比较</strong><br>
      <sub>R11 寄生提取后仿<br>1.2 V · 500 MHz · 0.6 V 共模<br>±0.5 mV 差分输入</sub><br><br>
      从重复计入的寄生电容，追到真实布线对能量、延迟和噪声的影响。<br><br>
      <a href="reports/jssc-2026-2821-dbsc-e/report.md">阅读完整记录 →</a>
    </td>
    <td width="33%" valign="top">
      <sub>JSSC 2026 · 电压基准</sub><br>
      <strong><a href="reports/jssc-2026-3636-voltage-reference/report.md">二阶补偿，温漂如何收敛？</a></strong><br><br>
      <a href="reports/jssc-2026-3636-voltage-reference/report.md">
        <img src="reports/jssc-2026-3636-voltage-reference/assets/fig-06.png" width="100%" alt="电压基准本次复现的 TT 工艺角前仿温度曲线" />
      </a><br>
      <strong>0.50 ppm/°C 温度系数</strong><br>
      <sub>晶体管级前仿 · TT 工艺角<br>约 10–85 °C 温区<br>65 nm CMOS</sub><br><br>
      记录斩波、动态元件匹配和修调的影响，区分电气仿真与热模型估算。<br><br>
      <a href="reports/jssc-2026-3636-voltage-reference/report.md">阅读完整记录 →</a>
    </td>
    <td width="33%" valign="top">
      <sub>ISSCC 2025 · 低压差稳压器</sub><br>
      <strong><a href="reports/isscc-2025-9-5-ldo/report.md">主环稳定，输出为何仍振荡？</a></strong><br><br>
      <a href="reports/isscc-2025-9-5-ldo/report.md">
        <img src="reports/isscc-2025-9-5-ldo/assets/fig-07.png" width="100%" alt="LDO 本次前仿的相位裕度—负载曲线与论文参考数据对照" />
      </a><br>
      <strong>45.9–55.8° 相位裕度</strong><br>
      <sub>晶体管级前仿 · 0.9 V 输出<br>1 mA–600 mA 负载<br>180 nm CMOS</sub><br><br>
      从局部环路定位振荡，在负载稳定性与直流调节精度之间寻找折中。<br><br>
      <a href="reports/isscc-2025-9-5-ldo/report.md">阅读完整记录 →</a>
    </td>
  </tr>
</table>

<sub>以上图片与指标来自对应报告的仿真记录；前仿、后仿及测试条件均按原报告标注，不代表硅片实测或第三方独立认证。</sub>

还可以继续读 **[ISSCC 2025 全 MOS 电压基准的跨工艺复现](reports/isscc-2025-4-6-vref/report.md)**：同一拓扑从 65 nm LP 迁移到 12 nm FinFET，哪些指标发生了变化？全部已归档稿件见 **[报告索引](index.json)**。

## 怎么读一篇复现报告

| 先看什么 | 关注什么 |
| :--- | :--- |
| **验证阶段与条件** | 前仿、后仿或实测；供电、温度、工艺角、输入与负载是否可比。 |
| **波形与指标对照** | 数值如何计算，论文参考与本次结果有什么差异。 |
| **过程与未完成项** | 哪些尝试有效，哪些假设被推翻，哪些结论仍需进一步验证。 |

## 写下你的复现过程

**模板统一展示信息，正文由你决定。** 章节名称、数量和写作方式不限；设计中的发现、失败尝试与尚未解决的问题，也值得记录。

1. **[复制报告模板](templates/example-report/)** — 在自己的 Fork 或工作分支中创建 `reports/<your-report-slug>/`，替换全部 `{{…}}` 占位内容。模板中的示例论文信息也要整组换成自己的赛题。
2. **填写元数据，整理正文与图片** — 在 `meta.json` 中标明对应论文、作者、工具链、验证阶段和三项摘要；在 `report.md` 中说明过程，图片放入该报告的 `assets/`。
3. **校验并提交 Pull Request** — 更新索引，人工核对数据、论文 DOI 与公开授权，勾选 PR 合规确认清单，等待维护者审阅。

在已克隆的仓库根目录执行：

```sh
git switch -c report/my-report
cp -R templates/example-report reports/my-report

# 编辑 meta.json、report.md；如有图，放入 reports/my-report/assets/
python3 scripts/validate_gallery.py --rebuild-index
python3 scripts/validate_gallery.py

git add reports/my-report index.json
git commit -m "Add reproduction report for my circuit"
```

随后推送自己的分支并发起 PR。经审阅合入 `main` 后，报告会同步到平台。字段说明、图片格式与投稿细节见 **[CONTRIBUTING.md](CONTRIBUTING.md)**。

### 已有报告，从原来的渠道修订

| 稿件来源 | 正文与信息填写 | 修订方式 |
| :--- | :--- | :--- |
| **GitHub PR 稿** | 本仓库的 `meta.json`、`report.md` 与可选图片；`source` 为 `github_pr`。 | 修改原报告目录，再提交 PR 审阅；不要新建一份重复报告。 |
| **oic 在线稿** | 按[在线投稿说明](CONTRIBUTING.md#使用-oic-在线投稿)准备 Markdown；赛题、作者和工具链来自平台关联记录。 | 在平台修订原稿，由平台核验作者或管理员身份；不要将已有在线稿重复投到本仓库。 |

网站设计报告专区同时展示这两类稿件，本仓库仅收录 GitHub PR 稿。`oic` 也支持同步在线预览并创建 PR，具体选项见 [oic 投稿工作流](https://github.com/OpenIC-Lab/oic#readme)；修订时以报告显示的来源为准。

<details>
<summary><strong>报告目录与展示约定</strong></summary>

```text
openic-gallery/
├── index.json                    # 已发布报告索引，由校验脚本重建
├── CONTRIBUTING.md               # 投稿字段、图片与修订说明
├── templates/
│   └── example-report/
│       ├── meta.json
│       └── report.md
├── scripts/
│   └── validate_gallery.py        # 结构与静态脱敏校验
└── reports/
    └── <your-report-slug>/
        ├── meta.json             # 论文、作者、工具链、阶段与摘要
        ├── report.md             # 设计分析正文
        └── assets/               # 可选的公开脱敏图表
```

- `slug` 与目录名一致，仅使用小写字母、数字和短横线；`noteNumber` 是唯一的至少三位十进制字符串，提交前检查 `index.json`。
- GitHub 稿的标题和导语写在 `meta.json`，正文不重复写 `# 标题` 或页头；正文至少包含一个 `##` 标题，平台自动生成目录与章节编号。
- `summaryNumbers` 填三组摘要，写清单位、条件和前仿、后仿或实测口径；未测或不能公开的内容如实标注。
- 图片可选，支持 PNG、JPG/JPEG、WebP 和 SVG。正文使用 `./assets/` 相对路径；`assets` 按出现顺序列出，`figureCount` 统计正文图片，独立封面不计入。
- 无图时使用 `figureCount: 0`、`assets: []` 和 `coverImage: ""`。完整格式以[当前模板](templates/example-report/)及[投稿指南](CONTRIBUTING.md)为准。

</details>

## 公开经验，保护本地设计

只提交获授权公开的元数据、脱敏正文与图表。论文 PDF、完整网表、原理图与版图数据库、商用 PDK、工艺模型、原始仿真数据、工程文件、未脱敏日志、凭据和本机路径均不得提交。

所有投稿遵守 **[参与打榜须知与合规声明](https://github.com/OpenIC-Lab/openic-challenges/blob/main/PARTICIPATION.md)**（规则版本：`2026-12-11-v1`）。自动检查用于辅助发现问题，不能替代对结果真实性和公开授权的人工核对。

---

<p align="center">
  <strong>每一次验证与复盘，都是下一次设计的起点。</strong><br><br>
  <a href="https://github.com/OpenIC-Lab/openic-challenges">选择下一道挑战</a> &nbsp; · &nbsp;
  <a href="https://github.com/OpenIC-Lab/oic">接入你的 Agent</a> &nbsp; · &nbsp;
  <a href="CONTRIBUTING.md">分享你的复现记录</a>
</p>
