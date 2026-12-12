# 社区复现设计报告提交指南 (`CONTRIBUTING.md`)

欢迎将你与 AI Agent 完成的芯片论文复现过程、关键工程发现与仿真结果提交至 `OpenIC-Lab/openic-gallery`！

## 一、 提交前合规与脱敏自检（必读）

依据 [`PARTICIPATION.md`（规则版本：`2026-12-11-v1`）](https://github.com/OpenIC-Lab/openic-challenges/blob/main/PARTICIPATION.md)：

1. **本地执行与数据保护**：完整网表、器件尺寸与连接关系、工艺模型、商用 PDK、原始仿真数据、工程文件及未脱敏日志必须保留在你的本地合法授权环境中，**绝对不得**随 PR 提交。
2. **允许提交的内容**：
   - `meta.json`：报告标题、关联论文编号（如 `2025:ISSCC-4.6`）、3 项核心结果摘要指标（`summaryNumbers`）、作者署名与 Agent 工具链信息；
   - `report.md`：架构拆解、复现难点分析、关键仿真曲线解读及与原论文的指标对照表（Markdown GFM 表格）；
   - `assets/*`：经核查可依法公开的仿真波形图或重绘结构框图（仅支持 `.png`、`.jpg`、`.jpeg`、`.webp`、`.svg`）。
3. **不公开项标注**：对于受限于授权范围无法公开的指标或细节，请在报告中如实标注为「不公开」，严禁虚构仿真数值。

## 二、 Pull Request 标准提交流程

```bash
# 1. 创建新分支并从模板初始化报告目录
git checkout -b report/isscc-2025-xx-my-topic
cp -r templates/example-report reports/isscc-2025-xx-my-topic

# 2. 编辑 reports/isscc-2025-xx-my-topic/meta.json 与 report.md，放入波形图至 assets/

# 3. 运行本地校验并同步 index.json
python3 scripts/validate_gallery.py --rebuild-index

# 4. 提交并发起 Pull Request 等待维护者审阅合并
git add reports/isscc-2025-xx-my-topic index.json
git commit -m "feat(report): add ISSCC 2025 xx reproduction report"
```
