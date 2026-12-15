# Paytm Pehla Nivesh
AI coach inside Paytm that helps first-time savers start investing from ₹100/month.

## Structure
| Folder | Purpose |
|---|---|
| `frontend/` | React + Vite app (chat/voice UI, plan, regret simulator, dip rehearsal) |
| `backend/` | FastAPI service (conversation, decision, simulation, guardrails, nudges, consent, integrations) |
| `data/` | Approved fund shelf, assumptions, test fixtures |
| `prompts/` | Versioned LLM prompts (human-reviewed templates) |
| `ml-notebooks/` | Readiness + drop-off model experiments |
| `pilot/` | 45-day pilot design, analytics, kill/scale metrics |
| `docs/` | Architecture, compliance (SEBI/DPDP/NPCI), research |
| `prototype/` | Original index.html prototype (03_Prototype) |
| `infra/` | Docker, CI/CD |

## Run
```bash
cp .env.example .env
docker compose up        # frontend :5173, backend :8000
```
