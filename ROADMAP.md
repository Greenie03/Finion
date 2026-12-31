# FINION ROADMAP

## LLM

1 - Communication : la première étape consistera à pouvoir communiquer avec le LLM à travers le terminal à l'aide du code. L'objectif simple est de faire une base de code pour communiquer.

2 - Mémoire : On veut pouvoir avoir des conversations persistantes et ce peu importe le moment. Pouvoir retenir une ou plusieurs conversations.

A partir d'ici on a une base pour un Agent Lambda, un Minion qui sera par la suite spécialisé selon mon bon vouloir

### OPTIONNEL

3 - API / Communication avec fonctions (Tools) : cette section ne sera surement pas utile pour ce projet mais pourra servir de base pour d'autres Minions qui auront besoin de communiquer avec des systèmes extérieurs.

## RAG / SPECIALISATION

1 - Chunking : Définir les paramètres de Chunking (type de transactions, date) afin d'avoir une meilleure indexation du chunk.

2 - Indexing : Génerer des Indexes à l'aide d'un modèle d'embedding cohérent avec nos données, préparer un benchmark pour ne pas choisir à l'aveugle

2 - Querying : Récupération du contexte en fonction de la requête fournie

3 - Prompt Formation : Intégrer le contexte récupéré afin de fournir un prompt cohérent et éviter les hallucinations

## INTERFACE

1 - API Permettant d'envoyer/recevoir réponses du LLM

2 - Construction d'une interface Web me permettant de communiquer autrement qu'avec le terminal