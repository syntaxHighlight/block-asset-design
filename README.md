# Block Asset Design

为方块、道具和机械资产提供制作经验与风格参考，涵盖外观、动作、交互和玩家文案。安装后只有一个 [`block-asset-design` 技能](skills/block-asset-design/SKILL.md)。它不绑定特定编辑器，不安装脚本，也不需要 Blender MCP、Python 或 Pillow。

## 安装

在使用技能的项目中运行以下命令，需要 Node.js。

```sh
npx skills add syntaxHighlight/block-asset-design --skill block-asset-design
```

使用本地源码时把仓库名换成本仓库的绝对路径。手动安装时复制 `skills/block-asset-design/`，其中 `styles/` 可以按需取舍。

旧版的专项技能和工具已退出分发。升级前先检查项目有没有直接从技能安装目录导入脚本，保留所需依赖和本地改动。已经独立存放在项目里的工具可继续使用。详见[迁移说明与旧版源码](docs/adr/0002-single-knowledge-skill.md)。

## 使用

> 给彩陶灯设计一组能和现有木屋家具搭配的纹样，保留釉色。
>
> 帮我分析这台冲压机为什么显得轻飘，正式动画由游戏代码驱动。
>
> 这台机器的面板和手册都在解释操作。哪些话可以删，哪些地方应该改控件？

[入口](skills/block-asset-design/SKILL.md)和 `knowledge/` 可以独立使用，涵盖[风格比较](skills/block-asset-design/knowledge/style-matching.md)、Minecraft 显示、机械关系、[交互与文案](skills/block-asset-design/knowledge/interaction-and-writing.md)、Blender 常见问题和可选算法。未收录的风格可以直接参考项目作品。

## 可选风格资料

每个系列独占 `skills/block-asset-design/styles/` 下的一个目录。新风格只需一份 `<名称>/style.md`，标题可带别名。例子、素材索引和许可按需放在同一目录内，相对链接留在目录里。增删风格不用修改通用入口或维护注册表。

随仓库提供的 Immersive Engineering（IE）资料在 `styles/immersive-engineering/`。其中 `resources/` 只含索引、来源记录和许可文本，不含原图、裁切图或模型。不需要 IE 时可以整目录移除。重新安装时，安装副本会随来源目录更新。

仓库未指定统一的代码或文档开源许可证。验证方法见[测试说明](tests/README.md)。
