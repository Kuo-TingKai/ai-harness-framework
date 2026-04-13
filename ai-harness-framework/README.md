# AI Harness Engineering Framework

一个完整的 **Multi-Agent AI-Driven SDLC 框架**，支持端到端的软件开发、测试、代码推送和 CI/CD 部署自动化，并能够在 overnight 模式下持续迭代。

## 核心特性

- 🤖 **多角色 AI Agent 协作** - Developer, Tester, SRE, Architect agents
- 🔄 **Overnight Loop Iteration** - 持续自动化迭代开发、测试、部署
- 📋 **Agent Rules 模板库** - 完整的 agent 行为规则定义
- 🔗 **E2E 工作流自动化** - Issue → Code → Test → Deploy 全流程
- 🎯 **可定制的代理策略** - 每个 agent 角色的独立配置
- 📊 **循环质量监控** - 每个迭代周期的性能指标追踪

## 项目结构

```
ai-harness-framework/
├── agents/                          # Agent 定义和规则
│   ├── rules/
│   │   ├── developer_agent.rules.yaml      # 软件开发者 agent 规则
│   │   ├── tester_agent.rules.yaml         # 测试 agent 规则
│   │   ├── sre_agent.rules.yaml            # SRE/DevOps agent 规则
│   │   └── architect_agent.rules.yaml      # 架构师 agent 规则
│   ├── developer_agent.py           # Developer Agent 实现
│   ├── tester_agent.py              # Tester Agent 实现
│   ├── sre_agent.py                 # SRE Agent 实现
│   └── architect_agent.py           # Architect Agent 实现
│
├── core/                            # 框架核心
│   ├── orchestrator.py              # Agent 编排和协作引擎
│   ├── loop_manager.py              # Overnight 循环管理
│   ├── communication.py             # Agent 间通信协议
│   └── state_machine.py             # 状态机管理
│
├── workflows/                       # 工作流定义
│   ├── e2e_workflow.yaml            # 完整 E2E 工作流
│   ├── issue_to_deploy.yaml         # Issue 到部署的工作流
│   └── feedback_loop.yaml           # 反馈循环工作流
│
├── config/                          # 配置文件
│   ├── agents.config.yaml           # Agent 全局配置
│   ├── llm_config.yaml              # LLM (Copilot/GPT) 配置
│   └── loop_config.yaml             # Overnight 循环配置
│
├── .github/workflows/              # GitHub Actions 工作流
│   ├── overnight-loop.yml           # Overnight 自动化执行
│   └── e2e-sdlc.yml                # E2E SDLC 工作流
│
└── examples/                        # 使用示例
    ├── simple_project/              # 简单项目示例
    └── advanced_project/            # 进阶项目示例
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 Agent

编辑 `config/agents.config.yaml`，设置：
- GitHub token
- GitHub Copilot API key
- 目标仓库信息
- LLM 模型配置

```yaml
agents:
  - name: developer
    role: software-developer
    capabilities: [code-generation, refactoring, bug-fixing]
    model: gpt-4  # or github-copilot
    
  - name: tester
    role: qa-engineer
    capabilities: [test-generation, test-execution, coverage-analysis]
    
  - name: sre
    role: devops-engineer
    capabilities: [deployment, monitoring, rollback]
    
  - name: architect
    role: system-architect
    capabilities: [design-review, performance-analysis, refactoring-decision]
```

### 3. 定义工作流

编辑 `workflows/e2e_workflow.yaml`：

```yaml
workflow:
  name: "E2E SDLC Automat with Agent Collaboration"
  stages:
    - stage: issue-analysis
      agent: architect
      
    - stage: implementation
      agent: developer
      
    - stage: testing
      agent: tester
      
    - stage: deployment
      agent: sre
      
    - stage: monitoring
      agent: sre
```

### 4. 启动 Overnight 循环

```bash
python -m core.loop_manager --mode=overnight --interval=6h
```

或通过 GitHub Actions 自动执行：

```bash
# 推送到 GitHub，自动触发 .github/workflows/overnight-loop.yml
git push origin main
```

## Agent 角色详解

### 👨‍💻 Developer Agent
- **职责**: 代码生成、bug 修复、功能实现
- **规则文件**: `agents/rules/developer_agent.rules.yaml`
- **能力**: 
  - 根据 issue 自动生成代码
  - 执行代码重构
  - 遵循编码标准和最佳实践
  - 提出代码改进建议

### 🧪 Tester Agent
- **职责**: 自动化测试生成、执行、覆盖率分析
- **规则文件**: `agents/rules/tester_agent.rules.yaml`
- **能力**:
  - 基于代码自动生成单元测试
  - 生成集成测试和 E2E 测试
  - 执行测试并生成覆盖率报告
  - 识别测试空白和边界条件

### 🔧 SRE Agent
- **职责**: 部署、监控、性能优化
- **规则文件**: `agents/rules/sre_agent.rules.yaml`
- **能力**:
  - 自动化部署到各个环境（dev/staging/prod）
  - 性能监控和告警配置
  - 自动回滚机制
  - 基础设施即代码（IaC）管理

### 🏛️ Architect Agent
- **职责**: 系统设计审查、性能分析、重构决策
- **规则文件**: `agents/rules/architect_agent.rules.yaml`
- **能力**:
  - 设计审查和架构评估
  - 性能瓶颈分析
  - 建议代码重构和优化
  - 技术债务评估

## Overnight 循环模式

框架支持全自动 overnight 循环迭代：

```
循环周期（每 6-12 小时一次）:
  1. 收集待办 Issue
  2. Developer Agent → 生成/修改代码
  3. Tester Agent → 运行测试、评估覆盖率
  4. Architect Agent → 代码审查、性能分析
  5. SRE Agent → 部署到 staging、验证
  6. 自动 Merge → 触发 CI/CD
  7. SRE Agent → 部署到生产环境
  8. 监控 & 生成报告
  9. 反馈循环 → 优化下一个周期
```

配置文件: `config/loop_config.yaml`

```yaml
overnight_loop:
  enabled: true
  interval: 6h                    # 每 6 小时循环一次
  max_iterations_per_cycle: 3     # 每个循环最多 3 次迭代
  retry_policy:
    max_retries: 2
    backoff_factor: 1.5
  
  success_criteria:
    test_pass_rate: 95            # 测试通过率 >= 95%
    coverage_threshold: 80        # 代码覆盖率 >= 80%
    performance_degradation: -5   # 性能不能下降超过 5%
```

## Agent 规则文件格式

每个 agent 都有对应的 `.rules.yaml` 文件，定义其行为、决策逻辑和约束：

```yaml
agent:
  name: developer
  model: gpt-4
  temperature: 0.7
  
rules:
  - name: "Code Generation"
    trigger: "issue.label == 'feature'"
    actions:
      - analyze_requirements
      - generate_code
      - follow_style_guide
      - add_comments
    constraints:
      - must_pass_linter
      - must_have_unit_tests
      - must_follow_architecture
  
  - name: "Bug Fixing"
    trigger: "issue.label == 'bug'"
    actions:
      - reproduce_bug
      - analyze_root_cause
      - implement_fix
      - validate_fix
    constraints:
      - must_include_regression_test
      - must_not_break_existing_tests
      
  - name: "Code Review"
    trigger: "pull_request.created"
    actions:
      - check_code_quality
      - verify_tests
      - suggest_improvements
```

## 通信协议

Agents 之间通过 **消息队列** 和 **共享状态** 进行通信：

```python
# Developer Agent 完成后通知 Tester Agent
developer.publish_event({
    "type": "code_ready",
    "branch": "feature/new-feature",
    "commit_sha": "abc123",
    "files_changed": ["src/main.py", "tests/test_main.py"]
})

# Tester Agent 接收事件并执行
tester.subscribe("code_ready")
tester.execute_tests()
```

## 集成 GitHub Copilot

框架原生支持 GitHub Copilot：

```python
from core.llm_provider import CopilotProvider

copilot = CopilotProvider(
    api_key="your-github-token",
    model="gpt-4"  # or "claude-3.5-sonnet"
)

# Agent 通过 Copilot 生成代码
code = copilot.generate_code(
    prompt="实现一个 RESTful API 用于用户管理",
    context=codebase_context
)
```

## 监控和日志

所有 agent 活动都被记录和监控：

```
logs/
├── developer_agent.log
├── tester_agent.log
├── sre_agent.log
├── architect_agent.log
└── orchestrator.log
```

通过 Web Dashboard 实时查看循环进度：

```bash
python -m core.dashboard --port=8000
```

访问 `http://localhost:8000` 查看：
- 当前循环进度
- Agent 状态
- 测试覆盖率
- 部署历史
- 性能指标

## 扩展和自定义

### 添加新 Agent

1. 创建 `agents/your_agent.py`
2. 继承 `BaseAgent` 类
3. 定义 `agents/rules/your_agent.rules.yaml`
4. 在 `config/agents.config.yaml` 中注册

```python
from core.base_agent import BaseAgent

class YourAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="your-agent")
    
    def execute(self, context):
        # 实现 agent 逻辑
        pass
```

### 自定义工作流

在 `workflows/` 目录创建新的 YAML 工作流，或通过编程方式：

```python
from core.orchestrator import Orchestrator

orchestrator = Orchestrator()
orchestrator.add_workflow("custom_workflow", {
    "stages": [...]
})
```

## 最佳实践

1. **定期审查 Agent 规则** - 每个迭代周期后调整规则以提高成功率
2. **设置适当的约束** - 防止 agent 做出高风险操作（如直接删除生产数据库）
3. **监控成本** - 跟踪 LLM API 调用成本
4. **备份和恢复** - 配置自动备份和回滚机制
5. **人工审核** - 关键决策（如生产部署）需要人工确认

## 故障排除

### Agent 循环停止

检查日志文件了解具体错误，常见原因：
- LLM API 配额用尽
- GitHub token 过期
- 测试失败率过高

### 低代码质量

调整 `agents/rules/developer_agent.rules.yaml` 中的 constraints 和 temperature

### 部署失败

检查 `agents/rules/sre_agent.rules.yaml` 的部署策略和环境配置

## 许可证

MIT

## 贡献

欢迎提交 Pull Request 和 Issue！

## 相关资源

- [GitHub Copilot API](https://docs.github.com/en/copilot/copilot-api)
- [LangChain Documentation](https://python.langchain.com/)
- [AutoGen Framework](https://microsoft.github.io/autogen/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
