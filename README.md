# Superpowers for Operit2

Superpowers v7.1.0 的 **非官方 Operit2 插件适配**，提供 15 个离线开发技能与随附参考资料。使用 ToolPkg API **2.0.1**；插件版本 **1.0.0**。

## 下载和导入

下载 [`artifacts/Superpowers.toolpkg`](artifacts/Superpowers.toolpkg?raw=true)，在 Operit2 的插件/包管理中选择本地导入并启用「Superpowers 技能库」。不需要解压。

对 AI 说：

> 使用 superpowers 插件的 list_skills 查看技能，再用 load_skill 加载 systematic-debugging，帮我排查这个错误：……

- `superpowers:list_skills`：列出 15 个技能及中文用途。
- `superpowers:load_skill`：按名称加载技能正文、Operit2 工具映射及附件。
- 只读取离线资料，不自动执行脚本、不覆盖原生 Skills，也不强制注入会话提示。

详见[插件使用与开发说明](com.local.superpowers/README.md)。

## 项目结构

```text
com.local.superpowers/  TypeScript 源码、技能资料、清单及 CommonJS 成品
artifacts/             可直接导入的 .toolpkg
check.py               成品及原始技能文件核对
```

## 本地构建和检查

需要 Node.js、npm、Python 3。先从当前 Operit2 的 PackageBuilder 复制 API 2.0.1 声明到 `types/v201/`（本仓库不再分发宿主 SDK），然后：

```sh
cd com.local.superpowers
npm install --ignore-scripts --no-bin-links
npm run build
cd ..
```

检查脚本还需要从上游下载固定版本归档作为独立对照：

```sh
curl -fL https://codeload.github.com/obra/superpowers/zip/refs/tags/v7.1.0 -o superpowers-v7.1.0.zip
python3 check.py
```

本机验收已覆盖构建、15 个技能及全部上游附件读取、非法路径拒绝，以及 Operit2 已安装插件的工具调用；不表示所有开发流程和所有平台均已测试。

## 来源与许可证

上游：[obra/superpowers v7.1.0](https://github.com/obra/superpowers/tree/v7.1.0)，提交 `522986dabe61efd8bee711a6ffe30df679cf6195`。

完整保留上游 81 个技能文件与 MIT 许可证，新增 Operit2 工具映射与封装。版权声明见 [LICENSE](LICENSE)。本项目不属于上游官方发行。
