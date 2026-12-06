# Analysis supplement

This supplement accompanies “Omission of the First Retest After a Visual Field Deterioration Alert.” It includes the analysis and figure scripts, aggregate outputs, and SHA-256 checksums for the source files used. Source records are available from the respective providers.

Create a `feasibility/` directory next to `analysis/` and obtain the following original files. Keep their original bytes and compare them with `input-sha256.txt`.

- `uwhvf-vf.csv`: [UWHVF, pinned VF_Data.csv](https://raw.githubusercontent.com/uw-biomedical-ml/uwhvf/0c07384b1345aca702f503a959d8815ff0bfa17a/CSV/VF_Data.csv).
- `grape-v1.xlsx`: [GRAPE workbook, release 1](https://ndownloader.figshare.com/files/41670009).
- `iu-subjects.xlsx` and `iu-fields.xlsx`: [Indiana University study data overview](https://nflperim.iu.edu/s/nflperimetrydata/page/dataoverview), [Master Subject List](https://nflperim.iu.edu/files/deidentifieddata/Swanson_SDS_DeidentifiedSheets/Master_Subject_List.xlsx) and [Visual Fields workbook](https://nflperim.iu.edu/files/deidentifieddata/Swanson_SDS_DeidentifiedSheets/Visual_Fields.xlsx).
- `lei-true.csv`, `lei-reliable.csv` and `lei-stable_reliable.csv`: the `true.csv`, `reliable.csv` and `stable_reliable.csv` files from the [pinned LEI-SFD release](https://github.com/Lions-Eye-Institute/LEI_SFD/tree/65e41aad77ec352ef93ac317146ae7768889aa47/LEI_SFD1).

From the supplement root, run `python analysis/replay.py` and then `python analysis/figures.py`. The analysis writes aggregate outputs to `analysis/results/`, and the figure script writes graphics to `figures/`. The original execution used Python 3.12.7, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1 and Matplotlib 3.11.2.
