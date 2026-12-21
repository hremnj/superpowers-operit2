"use strict";
Object.defineProperty(exports, "__esModule", { value: true });
exports.list_skills = list_skills;
exports.load_skill = load_skill;
/* METADATA
{
  "api_version": "2.0.1",
  "name": "superpowers",
  "display_name": {"zh":"Superpowers 技能库", "en":"Superpowers Skills"},
  "description": {
    "zh":"Superpowers 开发工作流。用户要求用 Superpowers 时先用 load_skill 加载 using-superpowers；需求设计、规划、TDD、调试、评审和验证可按需加载对应技能。用 list_skills 查看目录。",
    "en":"Superpowers development workflows. Start with load_skill(name=using-superpowers), or list_skills to choose a workflow for design, planning, testing, debugging, review or verification."
  },
  "category": "Development",
  "enabled_by_default": true,
  "tools": [
    {
      "name":"list_skills",
      "description":"列出离线技能名称及适用场景。选择相关技能后调用 load_skill。",
      "parameters":[]
    },
    {
      "name":"load_skill",
      "description":"读取一个技能及 Operit2 工具映射，按其流程处理当前任务。用返回的 files 中的相对路径再次调用可读取附件；不会执行脚本。",
      "parameters":[
        {"name":"name","type":"string","required":true,"description":"技能名，例如 using-superpowers、brainstorming 或 systematic-debugging。"},
        {"name":"file","type":"string","required":false,"description":"留空加载 SKILL.md；也可指定 files 中的文件，如 root-cause-tracing.md。"}
      ]
    }
  ]
}
*/
const library_js_1 = require("./library.js");
const scenarios = {
    'using-superpowers': '入口：选择适用的技能和工作流程',
    'brainstorming': '澄清需求、比较方案并确认设计',
    'writing-plans': '将已确认的设计拆成可验证的实施步骤',
    'using-git-worktrees': '为开发工作选择隔离的 Git 工作树',
    'executing-plans': '在当前会话中按计划逐项实施',
    'subagent-driven-development': '通过子代理逐项实施与评审计划',
    'dispatching-parallel-agents': '并行分派互不依赖的任务',
    'test-driven-development': '先写失败测试，再实现和重构',
    'systematic-debugging': '复现故障、追溯根因并验证修复',
    'requesting-code-review': '准备变更材料并请求代码评审',
    'receiving-code-review': '核实评审反馈，再调整实现',
    'verification-before-completion': '用实际检查结果支持完成声明',
    'finishing-a-development-branch': '确认测试结果并选择分支整合方式',
    'writing-skills': '编写、修改与验证技能',
    'diagnosing-superpowers': '定位 Superpowers 流程问题并准备问题报告'
};
function list_skills() {
    return Object.entries(scenarios).map(([name, description]) => ({ name, description }));
}
function load_skill(params) {
    const name = typeof params?.name === 'string' ? params.name.trim().replace(/^superpowers:/, '') : '';
    if (!Object.prototype.hasOwnProperty.call(library_js_1.documents, name)) {
        throw new Error('未找到该技能，请用 superpowers:list_skills 查看可用名称。');
    }
    const entries = library_js_1.documents[name];
    const file = params.file || 'SKILL.md';
    if (typeof file !== 'string' || !Object.prototype.hasOwnProperty.call(entries, file)) {
        throw new Error('无效的 file。省略 file 加载技能，再使用 files 中列出的相对路径。');
    }
    const content = entries[file];
    if (file !== 'SKILL.md')
        return { name, file, content };
    return {
        name, file,
        operit2: library_js_1.documents['using-superpowers']['references/operit2-tools.md'],
        files: Object.keys(entries).filter(path => path !== 'SKILL.md'),
        content
    };
}
