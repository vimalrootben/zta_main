# Zero Trust Architecture (ZTA) Platform

A lightweight, high-performance Zero Trust Endpoint Detection & Response (EDR) platform. The repository provides a streamlined, production-grade architecture preserving **100% of the active Python ZTA runtime, detection rules, adaptive policies, SQLite persistence, PowerShell response scripts, web dashboard, and test suites**.

---

## Repository Structure

```text
.
├── agent/                         # Endpoint Agent Subsystem
│   ├── commands/                  # Command authorization & receiver
│   │   ├── __init__.py
│   │   ├── authorization.py       # HMAC validation & token authorization
│   │   └── command_receiver.py    # Command loop & execution dispatch
│   ├── execution/                 # Safe script execution engine
│   │   ├── __init__.py
│   │   ├── script_executor.py     # AllowlistedScriptExecutor + ScriptExecutionResult
│   │   ├── script_registry.py     # Allowlisted benign test scripts
│   │   └── validators.py          # Input & parameter sanitizers
│   ├── rules/                     # Local agent-side detection
│   │   ├── __init__.py
│   │   └── local_rule_engine.py   # Offline rule matching engine
│   ├── storage/                   # Agent local persistence
│   │   ├── __init__.py
│   │   └── offline_queue.py       # SQLite offline event queue & journal
│   ├── __init__.py
│   ├── __main__.py                # python -m agent entry point
│   ├── agent_daemon.py            # Background agent loop & heartbeats
│   ├── collectors.py              # Windows wevtutil / Sysmon event collectors
│   ├── connection.py              # Explicit connection state machine
│   ├── network_identity.py        # Hostname & IP detection
│   ├── operational_logging.py     # Structured JSON logging & rotation
│   ├── state.py                   # Agent lifecycle & sync state machine
│   └── workers.py                 # Background worker supervisor & collectors
├── api/                           # Manager REST & Ingestion API
│   ├── __init__.py
│   ├── __main__.py                # python -m api entry point
│   ├── auth.py                    # Operator auth, RBAC & session management
│   ├── background.py              # Background worker thread & service monitor
│   ├── ingestion.py               # Bulk telemetry ingestion & durable staging
│   └── server.py                  # HTTP/WebSocket API server routes
├── dashboard/                     # Web User Interface
│   ├── assets/
│   │   ├── dashboard.css          # Glassmorphism dark/light design system
│   │   └── dashboard.js           # Real-time SPA, charts, modal controls
│   ├── __init__.py
│   ├── index.html                 # Single-page application HTML
│   └── run_dashboard.py           # Standalone dashboard server launcher
├── docs/                          # Documentation
│   ├── archive/                   # Historical task reports & checklists
│   ├── ARCHITECTURE.md            # System architecture overview
│   ├── BACKGROUND_COMPLETION_REPORT.md
│   ├── BASELINE.md
│   ├── CONTRACTS.md               # API & module contracts
│   ├── INSTALLATION.md            # Deployment & setup procedures
│   ├── MASTER_INTEGRATION_REPORT.md
│   ├── OPERATIONS_RUNBOOK.md
│   ├── PRODUCTION_DEPLOYMENT_CHECKLIST.md
│   ├── PROJECT_CLEANUP_REPORT.md
│   ├── PROJECT_WORKING_GUIDE.md
│   ├── STATUS.md
│   ├── WAZUH_DATA_FLOW.md
│   ├── WINDOWS_VALIDATION.md
│   └── ZTA_DATA_FLOW.md
├── engine/                        # Core Processing & Decision Pipeline
│   ├── correlation/               # Real-time event correlation
│   │   ├── __init__.py
│   │   └── engine.py              # Multi-event sliding window correlator
│   ├── events/                    # Event models & condition evaluators
│   │   ├── __init__.py
│   │   ├── conditions.py          # Tree condition evaluator (AND/OR/NOT)
│   │   ├── models.py              # TelemetryEvent dataclass & schema
│   │   ├── serialization.py       # JSON/dict event parsers
│   │   └── wazuh_adapter.py       # Wazuh alerts/Sysmon adapter
│   ├── policy/                    # Adaptive policy enforcement
│   │   ├── __init__.py
│   │   └── engine.py              # Risk-based policy evaluator
│   ├── response/                  # Active response orchestrator
│   │   ├── __init__.py
│   │   ├── command_builder.py     # Signed command payload builder
│   │   └── engine.py              # Response action decision engine
│   ├── risk/                      # Dynamic risk score engine
│   │   ├── __init__.py
│   │   └── engine.py              # Agent risk score & decay calculator
│   ├── trust/                     # Zero Trust score engine
│   │   ├── __init__.py
│   │   └── engine.py              # Dynamic trust score evaluator
│   ├── __init__.py
│   └── pipeline.py                # Unified manager processing pipeline
├── etc/                           # Configuration Templates
│   └── zta.conf                   # Default daemon & manager configuration
├── powershell/                    # Windows Active Response System
│   ├── scripts/                   # Production PowerShell response scripts
│   │   ├── kill_process.ps1       # Process termination with ownership checks
│   │   ├── local_account_control.ps1 # Local account containment & restore
│   │   ├── logoff_user.ps1        # WTS session termination & verification
│   │   └── network_isolation.ps1  # Endpoint isolation script
│   ├── __init__.py
│   ├── ps_executor.py             # Script runner with output capture
│   ├── quarantine.py              # Conservative local file quarantine handler
│   └── windows_sessions.py        # WTS query & session identity validation
├── ruleset/                       # Detection & Test Content
│   └── demo_rules.json            # MITRE ATT&CK & benign demo rule definitions
├── scripts/                       # Verification & Demo Framework
│   ├── demo/
│   │   ├── cleanup_demo.py        # Demo artifact cleanup
│   │   └── run_demo.py            # Unified demo CLI (--test process|file|network|port|all)
│   ├── cleanup_elevated_scratch.ps1 # Admin script to remove SYSTEM-locked temp dirs
│   ├── build_release_package.py   # Distribution packaging utility
│   ├── start_zta_local.py         # Local multi-service runner
│   └── test_windows.ps1           # Windows manual test harness
├── storage/                       # Relational Database Storage
│   ├── __init__.py
│   └── database.py                # SQLite schema, migrations & repository
├── tests/                         # Automated Pytest Suite (227 tests)
│   ├── conftest.py                # Shared fixtures & test database setup
│   ├── http_support.py            # Ephemeral HTTP server test fixtures
│   ├── test_adapter.py            # Wazuh adapter & event parsing tests
│   ├── test_agent_daemon.py       # Agent lifecycle & collector tests
│   ├── test_agent_engine.py       # Agent execution & installer tests
│   ├── test_agent_runtime_failures.py # Agent failure isolation & recovery
│   ├── test_background_completion.py  # Pipeline completion & evidence tests
│   ├── test_dashboard_integration.py  # Dashboard API & WebSocket tests
│   ├── test_demo_framework_and_analytics.py # Safe execution & analytics tests
│   ├── test_full_pipeline.py      # End-to-end event evaluation tests
│   ├── test_operator_auth.py      # Operator RBAC & session revocation tests
│   ├── test_powershell_executor.py # PowerShell active response tests
│   ├── test_real_logic_regressions.py # Regression & logic safety tests
│   ├── test_rules_policies_management.py # Rule/policy CRUD & condition tests
│   ├── test_safety_defaults.py    # Default configuration security tests
│   ├── test_storage_api.py        # Database migration & storage tests
│   ├── test_task2_agent_workers.py # Worker supervisor & event snapshot tests
│   ├── test_task3_communication.py # Comm state machine & reconnect tests
│   ├── test_task4_detection_pipeline.py # Detection pipeline & recovery tests
│   ├── test_task5_response_engine.py    # Response delivery & quarantine tests
│   ├── test_task6_observability.py      # Structured logging & WebSocket client tests
│   ├── test_task7_dashboard.py    # Dashboard truthful analytics tests
│   ├── test_task8_integration.py  # SQLite concurrency & mTLS validation tests
│   └── test_zta_end_to_end_scenarios.py # Multi-agent incident scenarios
├── AGENTS.md                      # Agent instructions & graph query guide
├── README.md                      # Primary project guide (this file)
├── __init__.py
├── __main__.py                    # python -m zta entry point
├── graphify.cmd                   # Local knowledge graph query runner
├── install-zta-agent.ps1          # Windows agent PowerShell installer
├── install-zta.sh                 # Linux/macOS install script (--verify runs tests)
├── pyproject.toml                 # Project metadata & pytest configuration
├── refresh_graphify.cmd           # Knowledge graph generation & refresh runner
├── requirements.txt               # Python package dependencies
├── zta.py                         # Manager launcher (dashboard + agent API)
└── zta_agent.py                   # Agent daemon launcher
```

---

## Quick Start

### 1. Requirements
- Python 3.11+
- SQLite 3.35+
- PowerShell 5.1+ (for Windows agent active responses)

### 2. Install & Start Manager

#### On Windows (PowerShell):
```powershell
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the unified manager (Dashboard on :8000, Agent API on :8080)
python zta.py --port 8000 --api-port 8080 --db zta_runtime.db
# or via module entry point:
python -m zta --port 8000 --api-port 8080 --db zta_runtime.db
```

#### On Linux / macOS (Bash):
```bash
# 1. Set up virtual environment and install dependencies
bash install-zta.sh

# 2. Run the unified manager
.venv/bin/python -m zta --port 8000 --api-port 8080 --db zta_runtime.db

# 3. Optionally verify the install with the test suite
bash install-zta.sh --verify
```

### 3. Accessing the SOC Dashboard

Once started, open your web browser:
- **Dashboard UI**: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Agent API & Ingestion**: [http://127.0.0.1:8080](http://127.0.0.1:8080)
- **WebSocket Feed**: `ws://127.0.0.1:8000/api/zta/ws`

#### Default Operator Credentials
Sign in using credentials defined in `admin-credentials.env`:
- **Username**: `admin` | **Password**: `Admin@12345678` | **Role**: `ADMIN`

*Additional built-in test operator roles:*
- `vimal` (`SOC_ANALYST`)
- `sethu` (`AUDITOR`)

### 4. Running the Endpoint Agent Locally (Optional / Testing)

```powershell
python zta_agent.py --manager-url http://127.0.0.1:8080 --agent-id agent-local-01 --token secret
# or via module:
python -m zta.agent.agent_daemon --manager-url http://127.0.0.1:8080 --agent-id agent-local-01 --token secret
```

### 5. Environment Variables

| Variable | Default | Description |
|---|---|---|
| `ZTA_DB_PATH` | `zta_runtime.db` | Manager SQLite database path |
| `ZTA_ADMIN_TOKEN` | — | Administrator bearer token for API automation |
| `ZTA_AGENT_TOKENS` | — | JSON map of agent ID → secret token (e.g. `{"agent-01":"secret"}`) |
| `ZTA_RISK_DECAY_PER_MINUTE` | `1.0` | Risk score decay rate per minute |
| `ZTA_ENABLE_NETWORK_ISOLATION` | `false` | Gate for network isolation active responses |

---

## Windows Agent Deployment

Run the automated agent installer from an **Administrator PowerShell** prompt on the target endpoint:

```powershell
.\install-zta-agent.ps1 -ManagerUrl 'https://YOUR-MANAGER:8080' -AgentId 'agent-win-01'
```

The script configures a dedicated Python virtual environment, secures ACLs for `SYSTEM` and `Administrators`, prompts securely for the agent authentication token, and registers a persistent Windows Scheduled Task (`ZTA Endpoint Agent`) executing as `SYSTEM`.

### Event Collection
The Windows agent monitors native event channels via `wevtutil`:
- **Microsoft-Windows-Sysmon/Operational**
- **Security** (4624 Logon, 4625 Failed Logon, 4688 Process Creation, etc.)
- **Microsoft-Windows-PowerShell/Operational** (4104 Script Block Execution)
- **System** and **Application**

Events are stored durably in the agent's local SQLite database before checkpoint advancement, ensuring zero telemetry loss during network disconnects.

---

## Zero Trust Processing Pipeline

```text
Telemetry Event
  │
  ▼
Durable SQLite Storage (Ingestion Stage)
  │
  ▼
Background Worker Dispatcher
  │
  ├──► Condition Tree Evaluator (AND / OR / NOT)
  │      └── Matched Detection Rule
  │
  ├──► Dynamic Risk & Trust Engine
  │      ├── Risk Score Increment & Natural Decay
  │      └── Trust Score Calculation
  │
  ├──► Adaptive Policy Evaluator
  │      ├── Linked-Rule Priority / Risk-Range Check
  │      └── Action Decision (MONITOR / ENFORCE / ALERT_ONLY)
  │
  └──► Response Orchestration
         ├── Predefined Allowlisted Command Builder
         ├── HMAC Signing & Identity Validation
         ├── Dispatch to Endpoint Agent
         └── Execution & Verification (Post-Action Status Check)
```

---

## Demo Framework

Run safe end-to-end detection triggers against a live manager using the unified demo CLI:

```powershell
# Trigger a single test type
python scripts\demo\run_demo.py --test process
python scripts\demo\run_demo.py --test file
python scripts\demo\run_demo.py --test network
python scripts\demo\run_demo.py --test port

# Run all four demo triggers
python scripts\demo\run_demo.py --test all

# Target a remote manager
python scripts\demo\run_demo.py --test all --manager-url http://YOUR-MANAGER:8080 --admin-token YOUR_TOKEN
```

---

## Active Response Security Controls

1. **User Session Logoff (LOGOFF_USER)** — Requires exact username and WTS session ID; verifies session ownership before execution.
2. **Process Termination (KILL_PROCESS)** — Requires exact PID and executable name; confirms `PROCESS_NOT_ACTIVE` post-execution.
3. **Network Isolation (NETWORK_ISOLATION)** — Applies firewall containment while preserving manager connectivity; gated by `ZTA_ENABLE_NETWORK_ISOLATION=true`.
4. **Local Account Containment (LOCK/UNLOCK_LOCAL_ACCOUNT)** — Reversible; saves enabled state before disabling and verifies postconditions on unlock.
5. **Conservative File Quarantine (QUARANTINE_FILE)** — SHA-256 pre/post validation; rejects symlinks, reparse points, and protected OS paths.
6. **Workstation Lock (LOCK_WORKSTATION)** — Locks active interactive desktop sessions via WTS API.
7. **Allowlist & Cryptographic Security** — Arbitrary shell commands are strictly rejected. All dispatches must match allowlisted action templates and carry valid HMAC SHA-256 signatures within a 5-minute validity window.

---

## Offline Protection & Reconnect Sync

- **Signed Policy Cache**: Agents cache active rules and policies locally during periodic heartbeats.
- **Offline Enforcement**: Permitted only for rules/policies explicitly marked `allow_offline=true` in `ENFORCE` mode.
- **Durable Offline Queue**: Telemetry generated during disconnects is journaled to `storage/zta_agent_offline.db`.
- **Atomic Reconnect Sync**: Upon reconnection, cached events and execution receipts are uploaded in atomic batches to `POST /api/v1/sync/offline`. Confirmed batches are acknowledged and purged cleanly without duplicate alert triggers.

---

## REST API Reference

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/v1/agents/heartbeat` | `POST` | Agent heartbeat, signed policy distribution, and pending command retrieval |
| `/api/v1/telemetry/bulk` | `POST` | Authenticated bulk telemetry ingestion with durable acceptance |
| `/api/v1/sync/offline` | `POST` | Atomic batch upload for offline event queues and execution receipts |
| `/api/v1/commands/result` | `POST` | Endpoint execution results with verification status |
| `/api/zta/commands` | `POST` | Administrator manual command dispatch to target agents |
| `/api/zta/rules` | `GET`, `POST` | Query or register detection and correlation rules |
| `/api/zta/policies` | `GET`, `POST` | Query or register adaptive zero trust policies |
| `/api/zta/incidents/{id}` | `GET` | Retrieve complete forensic chain for an incident |
| `/api/zta/background-services` | `GET` | Real-time health, heartbeats, and worker states |
| `/api/zta/ws` | `GET` | WebSocket live stream of events, alerts, commands, and metrics |

---

## Verification & Testing

```bash
# Run complete test suite
python -m pytest tests/ -q

# Run targeted subsystem tests
python -m pytest tests/test_demo_framework_and_analytics.py tests/test_dashboard_integration.py tests/test_operator_auth.py -v

# Validate Dashboard JavaScript syntax
node --check dashboard/assets/dashboard.js

# Compile all Python source files
python -m compileall -q .
```

For documentation, architecture details, and runbooks, refer to the [`docs/`](docs/) directory:
- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- [docs/INSTALLATION.md](docs/INSTALLATION.md)
- [docs/OPERATIONS_RUNBOOK.md](docs/OPERATIONS_RUNBOOK.md)
- [docs/ZTA_DATA_FLOW.md](docs/ZTA_DATA_FLOW.md)
- [docs/WINDOWS_VALIDATION.md](docs/WINDOWS_VALIDATION.md)
