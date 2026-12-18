# Shopping Agent : comparateur tech IA

Agent qui compare des produits tech selon un budget et des préférences,
résume les avis et recommande le meilleur choix.

## Stack
Python · OpenAI · LangGraph · Browserbase / Stagehand · Tavily · Streamlit

## Installation
```bash
uv sync
cp .env.example .env   # puis remplir les clés
uv run streamlit run app.py
```

## Structure
- `models.py` : contrat de données commun
- `tools/` : collecte web (search, extract, reviews)
- `agent/` : graphe, scoring, prompts
- `data/fixtures/` : données mockées pour le développement

## Équipe
- Personne A : Data & Web
- Personne B : Agent & Produit