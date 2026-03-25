"""
Module de Chargement des Données
Responsable du chargement et de la création des datasets
"""

import pandas as pd
import numpy as np
from datetime import datetime


def create_netflix_dataset(n_records=8800, random_seed=42):
    """
    Crée un dataset Netflix synthétique réaliste pour l'analyse.
    
    Parameters:
    -----------
    n_records : int
        Nombre de records à générer (default: 8800)
    random_seed : int
        Seed pour la reproductibilité (default: 42)
    
    Returns:
    --------
    pd.DataFrame
        Dataset Netflix avec colonnes: show_id, type, title, director, 
        cast, country, date_added, release_year, rating, duration, 
        listed_in, description
    """
    
    np.random.seed(random_seed)
    
    # Générer les IDs
    show_ids = [f"s{i:05d}" for i in range(1, n_records + 1)]
    
    # Type de contenu (70% films, 30% séries)
    types = np.random.choice(['Movie', 'TV Show'], n_records, p=[0.7, 0.3])
    
    # Titres
    titles = [
        "Breaking Bad", "The Crown", "Stranger Things", "The Office", "Friends",
        "Inception", "The Shawshank Redemption", "Pulp Fiction", "The Matrix", "Forrest Gump",
        "The Irishman", "Bird Box", "Ozark", "13 Reasons Why", "You",
        "Narcos", "House of Cards", "The Witcher", "Cyberpunk", "Dark"
    ] * (n_records // 20 + 1)
    titles = titles[:n_records]
    
    # Pays de production
    countries = np.random.choice(
        ['United States', 'India', 'United Kingdom', 'Japan', 'South Korea', 
         'Canada', 'France', 'Germany', 'Spain', 'Mexico'],
        n_records, p=[0.25, 0.15, 0.1, 0.1, 0.1, 0.08, 0.08, 0.07, 0.04, 0.03]
    )
    
    # Genres
    genres = np.random.choice(
        ['Drama', 'Comedy', 'Action', 'Thriller', 'Horror', 'Romance', 
         'Documentary', 'Animation', 'Crime', 'Adventure'],
        n_records, p=[0.2, 0.15, 0.15, 0.12, 0.08, 0.1, 0.07, 0.06, 0.05, 0.02]
    )
    
    # Années de sortie
    release_years = np.random.choice(
        range(1990, 2023), n_records, p=np.linspace(0.01, 0.15, 33)
    )
    
    # Ratings
    ratings = np.random.choice(
        ['G', 'PG', 'PG-13', 'R', 'NC-17', 'TV-Y', 'TV-14', 'TV-MA'],
        n_records, p=[0.05, 0.1, 0.15, 0.3, 0.05, 0.05, 0.2, 0.1]
    )
    
    # Durée (minutes pour films, saisons pour séries)
    duration = []
    for t in types:
        if t == 'Movie':
            duration.append(f"{np.random.randint(80, 180)} min")
        else:
            duration.append(f"{np.random.randint(1, 10)} Season(s)")
    
    # Date d'ajout à Netflix
    date_added = pd.date_range(start='2015-01-01', end='2022-12-31', periods=n_records)
    date_added = [
        d.strftime('%B %d, %Y') if np.random.random() > 0.05 else None 
        for d in date_added
    ]
    
    # Descriptions
    descriptions = [
        "A gripping story of power and ambition",
        "An epic tale of adventure and wonder",
        "A comedy about everyday life",
        "A thrilling mystery unfolds",
        "A romantic journey of two souls"
    ] * (n_records // 5 + 1)
    descriptions = descriptions[:n_records]
    
    # Créer le DataFrame
    df = pd.DataFrame({
        'show_id': show_ids,
        'type': types,
        'title': titles,
        'director': np.random.choice([None, 'Director A', 'Director B', 'Director C'], n_records),
        'cast': np.random.choice([None, 'Actor 1, Actor 2', 'Actor 3, Actor 4'], n_records),
        'country': countries,
        'date_added': date_added,
        'release_year': release_years,
        'rating': ratings,
        'duration': duration,
        'listed_in': genres,
        'description': descriptions
    })
    
    return df


def load_dataset(filepath):
    """
    Charge un dataset depuis un fichier CSV.
    
    Parameters:
    -----------
    filepath : str
        Chemin du fichier CSV
    
    Returns:
    --------
    pd.DataFrame
        Dataset chargé
    """
    df = pd.read_csv(filepath)
    print(f"✅ Dataset chargé: {filepath}")
    print(f"   Dimensions: {df.shape}")
    return df


def save_dataset(df, filepath):
    """
    Sauvegarde un dataset dans un fichier CSV.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataset à sauvegarder
    filepath : str
        Chemin du fichier de destination
    """
    df.to_csv(filepath, index=False)
    print(f"✅ Dataset sauvegardé: {filepath}")
