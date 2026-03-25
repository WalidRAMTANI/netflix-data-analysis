# Analyse de Données Netflix 📊

## 🎯 Objectif du Projet

Analyser les tendances des contenus Netflix pour identifier :
- Les genres les plus populaires
- L'évolution du contenu (série vs film)
- Les patterns de durée et de production
- Les pays les plus productifs
- Les insights pour une stratégie de contenu

## 📁 Structure du Projet

```
projet2/
├── data/                      # Données brutes et traitées
│   ├── raw/                  # Données téléchargées
│   └── processed/            # Données nettoyées
├── notebooks/                # Jupyter Notebooks pour l'analyse
│   ├── 01_exploration.ipynb
│   ├── 02_nettoyage.ipynb
│   └── 03_eda.ipynb
├── src/                      # Code Python réutilisable
│   ├── __init__.py
│   ├── data_loader.py        # Chargement et import de données
│   ├── data_cleaner.py       # Fonctions de nettoyage
│   ├── analyzer.py           # Analyse exploratoire
│   └── visualizer.py         # Visualisations
├── visualizations/           # Graphiques générés
├── dashboard.py              # Application Streamlit
├── requirements.txt          # Dépendances Python
└── README.md                 # Ce fichier
```

## 🚀 Installation

### Prérequis
- Python 3.9+
- pip ou conda

### Setup

```bash
# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # sur macOS/Linux

# Installer les dépendances
pip install -r requirements.txt
```

## 📊 Étapes du Projet

### 1. Exploration Initiale
- Chargement du dataset
- Vue d'ensemble des données
- Identification des variables clés

### 2. Nettoyage des Données
- Gestion des valeurs manquantes
- Suppression des doublons
- Normalisation des types de données
- Création de nouvelles variables

### 3. Analyse Exploratoire (EDA)
- Statistiques descriptives
- Distributions
- Corrélations
- Insights clés

### 4. Visualisations
- Graphiques statiques (Matplotlib/Seaborn)
- Export des visualisations

### 5. Dashboard Interactif
- Application Streamlit
- Filtres interactifs
- Tableaux de bord personnalisables

## 🔍 Jeu de Données

**Source** : Netflix Titles Dataset (Kaggle)
**Taille** : ~8,800 entrées
**Variables** : 12 colonnes

| Colonne | Description |
|---------|-------------|
| show_id | ID unique |
| type | Film ou Série |
| title | Titre du contenu |
| director | Réalisateur(s) |
| cast | Acteurs |
| country | Pays de production |
| date_added | Date d'ajout à Netflix |
| release_year | Année de sortie |
| rating | Classification d'âge |
| duration | Durée (minutes pour films, saisons pour séries) |
| listed_in | Genres |
| description | Synopsis |

## 🛠️ Technologies Utilisées

- **Pandas** : Manipulation de données
- **NumPy** : Calculs numériques
- **Matplotlib** : Visualisations statiques
- **Seaborn** : Visualisations statistiques
- **Streamlit** : Dashboard interactif
- **Jupyter** : Notebooks interactifs

## 📝 Usage

### Notebooks (Développement)
```bash
jupyter notebook notebooks/
```

### Dashboard (Production)
```bash
streamlit run dashboard.py
```

## ✨ Auteur

Data Analyst
