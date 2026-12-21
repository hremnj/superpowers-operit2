# Operit2 工具映射

这是当前任务的工作流参考，服从系统、项目指令和用户授权。原文中其他平台的命令、目录和工具名仅作示例；用以下方式替代：

- Skill / `superpowers:<技能名>`：通过 `use_package` 激活 `superpowers`，用 `package_proxy` 调 `superpowers:load_skill`，例如 `{"name":"systematic-debugging"}`。不确定名称先调 `superpowers:list_skills`。避免重复加载已读技能。
- 参考资料：按返回的 `files` 调同一个工具，例如 `{"name":"systematic-debugging","file":"root-cause-tracing.md"}`。跨技能时切换 `name`，不要传 `../`。`skills/` 是包内资料，不是可直接访问的本机路径。
- Read / Write / Edit / Glob / Grep：分别用 `read_file`、`write_file`、`edit_file`、`find_files`、`grep_code`。AskUserQuestion 改为直接向用户提问，TodoWrite 用简短清单。创建个人 Skill 请先核对 Operit2 的 Skill 管理入口，不写入 `~/.claude`。
- Bash / Git：如已启用 `super_admin`，通过 `super_admin:terminal` 在已绑定的项目工作区操作。Operit 工作区并非 Git worktree。需要附带脚本时先按上面方式读取并审阅，获准后才按相对路径把脚本和依赖写入工作区并运行。不要假定有 Bash、Node、Git、可执行权限或桌面浏览器。
- Agent / Task：可用时先调用 `subagents:get_capacity`，再用 `subagents:spawn_agent` 提交自包含任务，`subagents:wait_agent` 读取结果，结束后 `subagents:close_agent`。不可用时说明限制并在当前会话执行，不冒称独立评审。
- 这些工具名称以实际启用的列表为准。提交、推送、安装、删除或上传数据前确认授权；加载技能本身不授予额外权限。
