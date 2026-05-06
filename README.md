# Système Médical Multi-Agents

**Système d'orientation clinique assistée par IA avec orchestration multi-agents utilisant LangGraph, FastAPI et Streamlit.**

## 🎯 Objectif

Ce projet académique implémente un système multi-agents pour l'orientation clinique, conforme aux exigences du cahier des charges. Le système permet une consultation médicale structurée avec :

- Diagnostic assisté par IA (5 questions cliniques)
- Validation médicale (Human-in-the-Loop)
- Rapport final structuré
- Intégration MCP (Model Context Protocol)

## 🏗️ Architecture

### Backend (LangGraph + FastAPI)
```
backend/
├── app/
│   ├── state.py              # État MedicalState (conforme cahier des charges)
│   ├── graph.py              # Graphe LangGraph compilé
│   ├── api.py                # API REST FastAPI (6 endpoints)
│   ├── session_storage.py     # Gestion des sessions
│   ├── nodes/                # 4 agents métiers
│   │   ├── supervisor.py      # Orchestrateur du workflow
│   │   ├── diagnostic_agent.py    # Agent diagnostic (5 questions)
│   │   ├── physician_review.py     # Validation médecin (HITL)
│   │   └── report_agent.py        # Génération rapport final
│   └── tools/                # Outils LLM et MCP
│       ├── patient_tools.py   # Questions cliniques adaptatives
│       ├── care_tools.py      # Synthèse et recommandations
│       └── mcp_client.py     # Client MCP (4 outils médicaux)
├── langgraph.json           # Configuration LangGraph Studio
└── requirements.txt         # Dépendances Python
```

### Frontend (Streamlit)
```
frontend/
├── app.py                  # Routeur principal
├── page_accueil.py         # Écran 1: Saisie cas patient
├── page_consultation.py     # Écran 2: Questions/Réponses patient
├── page_medecin.py         # Écran 3: Revue médecin
├── page_rapport.py         # Écran 4: Rapport final
├── api_client.py           # Client HTTP backend
└── requirements.txt       # Dépendances frontend
```

## 🤖 Agents Implémentés

### 1. Supervisor
- **Rôle**: Orchestration du flux de travail
- **Fonction**: Décide l'étape suivante selon l'état
- **Transitions**: diagnostic_agent → physician_review → report_agent → FINISH

### 2. Diagnostic Agent
- **Rôle**: Entretien clinique avec patient
- **Fonctionnalités**:
  - 5 questions cliniques adaptatives
  - Analyse MCP des symptômes
  - Détection automatique des red flags
  - Synthèse clinique préliminaire
  - Recommandations intermédiaires

### 3. Physician Review
- **Rôle**: Validation médicale (Human-in-the-Loop)
- **Fonctionnalités**:
  - Revue de la synthèse diagnostique
  - Saisie des observations cliniques
  - Prescription du traitement
  - Interruption obligatoire

### 4. Report Agent
- **Rôle**: Génération du rapport final
- **Fonctionnalités**:
  - Rapport structuré professionnel
  - Analyse MCP des interactions médicamenteuses
  - Format médical complet
  - Disclaimer académique obligatoire

## 🔧 Outils MCP Intégrés

1. **Symptom Checker** - Analyse IA des symptômes
2. **Medical Reference** - Références médicales dynamiques
3. **Red Flag Detector** - Détection automatique des urgences
4. **Drug Interaction** - Vérification des interactions médicamenteuses

## 📡 API Endpoints

| Méthode | Endpoint | Description |
|----------|-----------|-------------|
| POST | `/sessions/start` | Créer une nouvelle session |
| POST | `/consultation/start` | Démarrer une consultation |
| POST | `/consultation/resume` | Reprendre une consultation |
| GET | `/consultation/{thread_id}` | État d'une consultation |
| GET | `/consultation/{thread_id}/report` | Rapport final |
| GET | `/health` | Health check |

## 🚀 Installation

### Prérequis
- Python 3.11+
- OpenAI API Key
- Git



### Accès aux services
- **Frontend**: http://localhost:8501
- **API Backend**: http://localhost:8000
- **Documentation API**: http://localhost:8000/docs

### Workflow utilisateur
1. **Accueil** - Patient décrit sa plainte et antécédents
2. **Consultation** - Agent diagnostic pose 5 questions cliniques
3. **Validation** - Médecin révise et valide avec traitement
4. **Rapport** - Génération du rapport final structuré
