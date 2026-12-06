# 青光眼视野随访 · TVST 投稿材料

稿件题名 *Omission of the First Retest After a Visual Field Deterioration Alert*。

这是供作者换机使用的私有归档。TVST 版主稿与投稿信已准备，署名和声明待补。归档不代表已上传到期刊或已投稿。

## 换电脑取回文件

在新电脑登录有本私有仓库权限的 GitHub 账号。在 Codex 中选择克隆仓库并打开目录，或运行：

```bash
gh auth login
gh repo clone 2023Anita/ophthalmology-public-data-tvst
cd ophthalmology-public-data-tvst
python3 tools/verify_archive.py
```

Windows 可将 `python3` 换为 `py -3`。也可登录 GitHub 后从仓库菜单下载 ZIP。

打开 [submission/](submission/)，即可取用 [主稿](submission/TVST_Manuscript.docx)、[投稿信](submission/TVST_Cover_Letter.docx)、[600 dpi 图件](submission/Figures/)、[独立 Word 表格](submission/TVST_Tables.docx)、[投稿字段文本](submission/TVST_Submission_Fields.txt)和[复现附件](submission/TVST_Analysis_Supplement.zip)。主稿已内含 3 张表，系统要求表格分开上传时核对审稿预览里只出现一套。先完成[投稿前待补清单](submission/TVST_投稿前待补清单.md)，包含署名、机构、通讯作者、声明和期刊页面核对。

[archive/](archive/) 保留本聊天的 8 件原始交付物，含 TVST 完整投稿准备包、英文修订稿 HTML、原分析包、选题报告和候选文献表。

## 复现已有研究

下载投稿文件无需安装分析依赖或重跑。需重跑时先按所列数据源使用条款从提供方获取原记录。任何已存在的文件都要通过 SHA-256 校验。所需版本为 Python 3.12，原研究使用 3.12.7。

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r study/requirements.txt
.venv/bin/python tools/fetch_inputs.py
.venv/bin/python study/analysis/replay.py
.venv/bin/python study/analysis/figures.py
```

Windows 的虚拟环境解释器是 `.venv\Scripts\python.exe`。下载脚本若碰到提供方页面限制，可按 [数据源和按版本下载说明](study/README.md) 手工获取文件并放在 `study/feasibility/`，再执行校验。仓库包含固定版本、校验值、脚本及汇总输出。个体级原始记录由数据提供方分发。

重新运行会更新 `study/analysis/results/` 的本地副本，并生成 `study/figures/`。远端归档及 `submission/` 中已格式化的图表不受影响。若要保留重跑和归档的汇总输出并排比较，可在独立克隆中重跑。
