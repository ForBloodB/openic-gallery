# 投稿指南：统一展示，正文自由

复制 [example-report](templates/example-report/) 后，替换或删除所有 `{{…}}` 占位内容。模板借用 JSSC-2026-2821 的论文信息示范字段格式，**不是一篇新报告**；请将论文信息整组换成自己的赛题。不要把已有的在线报告重复投到本仓库。

## 哪些内容由平台统一展示？

| 页面位置 | GitHub 稿件填写方式 |
| --- | --- |
| 标题、导语 | `title`、`deck`。正文不要再写 `# 标题`，也不要手写页头或 HTML 工具栏。 |
| 作者与工具 | `author` 为 GitHub 登录名，`authorHandle` 为 `@登录名`，可带 `/Agent名`。`harness`、`model` 如实填写，可写「不公开」。 |
| 日期与阶段 | `publishedAt` 为 `YYYY-MM-DD`；`category`、`pdkNode`、`stageTag` 描述方向、可公开的实际工艺和复现阶段。 |
| 对应赛题、Paper DOI | 从[题库](https://github.com/OpenIC-Lab/openic-challenges)同一题的 `spec.yaml` 核对 `paperUid`（`challenge_id`）、`venue`、`year`、`shortCode`、`officialRef` 和 `doiUrl`（`https://doi.org/10.…`，不是 PDF 地址）。 |
| Source | `source` 固定为 `github_pr`。平台从 `reports/<slug>/report.md` 生成源文件链接，不手填 `repoPath`。 |
| 三项摘要 | `summaryNumbers` 填三组 `label` 和 `value`，注明条件、单位和前仿、后仿或实测口径。未测、不可比或不公开请直说，不能用论文参考值冒充本次结果。 |
| CONTENTS | 正文至少一个 `## 自拟标题`，可用 `### 自拟小节`。章节名称、数量、顺序和文风均不限。平台自动生成目录与章节编号。 |
| Edit Report | 不在文章中配置权限。仓库稿通过 GitHub 编辑、审阅和合并；在线稿由平台核验作者或管理员身份后修订。 |

`slug` 必须与目录名相同，使用小写字母、数字和短横线。`noteNumber` 为唯一的至少三位十进制字符串，如 `"004"`；提交前检查 `index.json`。`disclaimerVersion` 使用当前规则版本。

## 图片可选，正文不要求固定栏目

无图时保留模板中的 `figureCount: 0`、`assets: []`、`coverImage: ""`。有图时，按正文出现顺序在 `assets` 列出文件，`figureCount` 为正文图片数，独立封面不计入。仅支持 PNG、JPG/JPEG、WebP 和 SVG。

```json
{"figureCount": 1, "assets": ["assets/fig-01.png"], "coverImage": "assets/cover.png"}
```

图片独占一行，图注写在方括号中。正文路径以 `./assets/` 开头，平台自动编号，无需在图注重复编号。

```md
![室温下的比较器判决波形](./assets/fig-01.png)
```

## 提交前检查

遵守[参与打榜须知与合规声明（2026-12-11-v1）](https://github.com/OpenIC-Lab/openic-challenges/blob/main/PARTICIPATION.md)。只提交获授权公开的元数据、脱敏正文和图片。论文 PDF、完整网表、器件尺寸与连接关系、原理图、版图、工艺模型、商用 PDK、原始仿真数据、工程文件、未脱敏日志和本机路径均不得提交。

```sh
git switch -c report/my-report
cp -R templates/example-report reports/my-report
# 编辑 meta.json、report.md；如有图，放入 reports/my-report/assets/
python3 scripts/validate_gallery.py --rebuild-index
python3 scripts/validate_gallery.py
git add reports/my-report index.json
git commit -m "Add reproduction report for my circuit"
```

提交 PR 等待审阅。自动检查不能替代人工核对论文 DOI、数据真实性和公开授权。

## 使用 oic 在线投稿

`oic report submit` 不需要复制本仓库的 `meta.json`。Markdown 首行用 `# 报告标题`，下接简短导语；用 `##`、`###` 分节。赛题、作者与工具链来自关联记录，摘要取已填写的前三项结果。请勿将投稿账号、编辑权限或平台链接写入正文。没有章节的旧稿可通过正文和插图导航，无需改写原稿。
