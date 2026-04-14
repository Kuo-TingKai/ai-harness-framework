# 架構決策記錄 (ADR)

## ADR-001: Multi-Agent 協作架構

**Status:** Accepted

### Context
需要一個能夠支持多種 AI 角色（Developer、Tester、SRE、Architect）共同參與 SDLC 的框架。

### Decision
採用基於狀態機的 Agent Orchestrator，通過消息隊列連接各個 agents。

### Rationale
- 解耦：agents 之間通過事件通信，不緊耦合
- 可擴展性：易於添加新 agents
- 可觀測性：完整的事件日誌和追蹤

### Consequences
- ✅ 系統更靈活、易於維護
- ⚠️ 增加了消息隊列的複雜度
- ⚠️ 需要更小心地處理分布式事務

---

## ADR-002: YAML 配置驅動

**Status:** Accepted

### Context
需要一種方式讓用戶無需修改代碼就能訂製 agents 的行為。

### Decision
使用 YAML 文件定義 agent 規則、工作流和循環配置。

### Rationale
- 易讀易寫
- 版本控制友好
- 可熱加載

### Consequences
- ✅ 配置管理變得簡單
- ⚠️ 需要驗證 YAML 配置的有效性

---

## ADR-003: GitHub Actions 作為基礎設施

**Status:** Accepted

### Context
需要一個可靠的方式來調度 overnight 循環和執行工作流。

### Decision
使用 GitHub Actions 作為工作流執行引擎。

### Rationale
- 原生集成 GitHub
- 免費額度充足
- 完整的日誌和審計

### Consequences
- ✅ 無需維護額外的調度基礎設施
- ⚠️ 受 GitHub Actions 的限制
