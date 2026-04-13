# 架构决策记录 (ADR)

## ADR-001: Multi-Agent 协作架构

**Status:** Accepted

### Context
需要一个能够支持多种 AI 角色（Developer、Tester、SRE、Architect）共同参与 SDLC 的框架。

### Decision
采用基于状态机的 Agent Orchestrator，通过消息队列连接各个 agents。

### Rationale
- 解耦：agents 之间通过事件通信，不紧耦合
- 可扩展性：易于添加新 agents
- 可观测性：完整的事件日志和追踪

### Consequences
- ✅ 系统更灵活、易于维护
- ⚠️ 增加了消息队列的复杂度
- ⚠️ 需要更小心地处理分布式事务

---

## ADR-002: YAML 配置驱动

**Status:** Accepted

### Context
需要一种方式让用户无需修改代码就能定制 agents 的行为。

### Decision
使用 YAML 文件定义 agent 规则、工作流和循环配置。

### Rationale
- 易读易写
- 版本控制友好
- 可热加载

### Consequences
- ✅ 配置管理变得简单
- ⚠️ 需要验证 YAML 配置的有效性

---

## ADR-003: GitHub Actions 作为基础设施

**Status:** Accepted

### Context
需要一个可靠的方式来调度 overnight 循环和执行工作流。

### Decision
使用 GitHub Actions 作为工作流执行引擎。

### Rationale
- 原生集成 GitHub
- 免费额度充足
- 完整的日志和审计

### Consequences
- ✅ 无需维护额外的调度基础设施
- ⚠️ 受 GitHub Actions 的限制
