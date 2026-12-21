# Superpowers 开发助手 · Operit2

`com.local.superpowers` 1.0.0 · ToolPkg API 2.0.1 · 非官方移植

## 导入和调用

在 Operit2 的插件/包管理页选择本地导入，选中 **Superpowers.toolpkg**，不需要解压。打开「Superpowers 开发助手」并确认「Superpowers 技能库」（`superpowers`）已启用。若已有独立同名技能，可明确要求使用 **superpowers 插件的 load_skill 工具**。

例如发给 AI：

> 使用 superpowers 插件的 list_skills 列出可用技能，再用 load_skill 加载 systematic-debugging，按它的流程帮我排查这个错误：……

| 工具 | 示例参数 | 结果 |
| --- | --- | --- |
| `superpowers:list_skills` | `{}` | 15 个技能名和中文用途 |
| `superpowers:load_skill` | `{"name":"using-superpowers"}` | 操作说明、附件列表与原始技能正文 |
| `superpowers:load_skill` | `{"name":"systematic-debugging","file":"root-cause-tracing.md"}` | 所选附件的文本 |

本插件以工具方式提供技能，不向原生 Skills 目录写文件，不在会话启动时强制插入提示。AI 需调用工具后再根据返回的说明工作。原文为英文；`operit2` 字段是当前宿主的中文调用说明。插件离线读取，脚本按文本提供，不自动运行。执行终端命令、子代理任务等需要相应的宿主工具和用户授权。

## 源码和构建

`src/` 为入口及工具，`skills/` 为随包资料，新增 `skills/using-superpowers/references/operit2-tools.md` 解释 Operit2 工具映射。`dist/` 中是编译后的 CommonJS 和生成的离线数据模块，不要直接编辑这些生成文件。

工作区内已准备好编译器，进入 `com.local.superpowers` 执行 `npm run build`，生成 `../artifacts/Superpowers.toolpkg`。在其他机器从归档重建时需 Node.js、npm、Python 3；把 Operit2 PackageBuilder 的 API 2.0.1 声明复制到同级 `../types/v201/`，再在项目目录运行 `npm install --ignore-scripts --no-bin-links` 和 `npm run build`。导入和使用成品不需要这些开发依赖。

## 来源

[obra/superpowers v7.1.0](https://github.com/obra/superpowers/tree/v7.1.0)，提交 `522986dabe61efd8bee711a6ffe30df679cf6195`。随包保留该版本 `skills/` 的全部原始文件和 MIT 许可证，版权归 Jesse Vincent。此包不是上游官方发行版。
