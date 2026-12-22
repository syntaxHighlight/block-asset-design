# ADR 0002　将制作经验、风格和素材合并到一个技能

2026-12-15，已采用。取代 [ADR 0001](0001-simplify-distribution-and-remove-skvm.md) 中的嵌套技能和项目工具复制方案。保留原安装名和仓库安装入口。

同一台机器可以由 Blender 提供静态网格，导出器补充零件，游戏代码计算运动。原先按制作阶段分发的指令容易把一种工具的前提套到整个项目上。新版只保留一个入口。通用经验和可替换算法放在 `knowledge/`。

风格资料按系列放在 `styles/<名称>/`，由 `style.md` 引出本系列的例子和可选素材来源。通用入口只说明如何找到系列，避免增加或移走一套资料时还要维护中央清单。项目专有的约定留在项目内。

## 已有项目升级

- 原来的专项技能名称不再单独注册。把仍需使用的调用改为 `block-asset-design` 并说明具体任务。
- 若已有脚本从技能安装目录加载模块，升级前先移除这种运行时依赖。项目已有独立副本时保留本地适配。仍需旧算法的项目，可从旧版源码取回相应文件和依赖，在项目中单独维护。例如 `fill_regions.py` 还会从同目录加载 `material_noise.py` 并使用 Pillow。
- IE 目录从 `references/material-library/ie-textures/` 移至 `styles/immersive-engineering/resources/`。条目 ID、原始目录数据、来源哈希和许可文本保持不变。

[旧版源码与配套测试](https://github.com/syntaxHighlight/block-asset-design/tree/f0267aec5fb37336aef6916ecc119db06c11c8a5) 固定在本仓库提交 `f0267ae`。本地可以按需查阅，例如 `git show f0267ae:skills/block-asset-design/texture/scripts/fill_regions.py`。旧脚本的选型、阈值和输入格式只适用于该实现。
