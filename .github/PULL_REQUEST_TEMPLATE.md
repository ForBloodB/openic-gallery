## 复现报告基本信息

- **关联论文编号 (`paperUid`)**: 例如 `2025:ISSCC-4.6`
- **报告目录路径**: `reports/<your-slug>/`
- **使用的 Agent / 仿真工具链**: 例如 `Claude Code + Cadence Spectre`

## 参与打榜须知与合规确认（规则版本：`2026-12-11-v1`）

请逐项核查并勾选（未全部确认的 PR 将不予合并）：

- [ ] 我已阅读并遵守 [`PARTICIPATION.md` (`2026-12-11-v1`)](https://github.com/OpenIC-Lab/openic-challenges/blob/main/PARTICIPATION.md) 全部条款；
- [ ] 本次提交**不包含**任何原始电路网表（`.sp/.scs/.cdl`）、原理图（`.oa/.sch`）、版图（`.gds/.lef/.def`）、商用 PDK 文件或原始二进制波形数据库；
- [ ] `report.md` 与 `assets/` 中的所有图表、文字均已完成脱敏核查，无宿主机敏感绝对路径或受 NDA 限制的参数泄漏；
- [ ] 报告中的所有仿真结果均来自真实本地仿真，未虚构任何数值；
- [ ] 已运行 `python3 scripts/validate_gallery.py --rebuild-index` 且校验通过。
