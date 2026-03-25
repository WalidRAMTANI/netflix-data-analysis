"""
Module de Nettoyage des Données
Fonctions pour le prétraitement et la normalisation des données Netflix
"""

import pandas as pd
import numpy as np
from typing import Tuple


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Gère les valeurs manquantes selon la stratégie appropriée.
    
    Strategy:
    - date_added, director, cast: remplir avec 'Unknown'
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame avec valeurs manquantes
    
    Returns:
    --------
    pd.DataFrame
        DataFrame avec valeurs manquantes traitées
    """
    
    df = df.copy()
    
    # Remplir avec 'Unknown' pour les colonnes texte
    text_cols = ['date_added', 'director', 'cast']
    for col in text_cols:
        if col in df.columns:
            before = df[col].isnull().sum()
            df[col].fillna('Unknown', inplace=True)
            print(f"  • {col}: {before} valeurs remplies")
    
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Supprime les lignes dupliquées.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame potentiellement avec doublons
    
    Returns:
    --------
    pd.DataFrame
        DataFrame sans doublons
    """
    
    before_count = len(df)
    df = df.drop_duplicates()
    removed = before_count - len(df)
    print(f"  • Doublons supprimés: {removed}")
    
    return df


def normalize_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalise les types de données.
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame avec types à normaliser
    
    Returns:
    --------
    pd.DataFrame
        DataFrame avec types normalisés
    """
    
    df = df.copy()
    
    # release_year: int
    if 'release_year' in df.columns:
        df['release_year'] = df['release_year'].astype('int32')
        print(f"  • release_year → int32")
    
    # type: category
    if 'type' in df.columns:
        df['type'] = pd.Categorical(df['type'])
        print(f"  • type → category")
    
    # listed_in (genre): category
    if 'listed_in' in df.columns:
        df['listed_in'] = pd.Categorical(df['listed_in'])
        print(f"  • listed_in → category")
    
    # rating: category
    if 'rating' in df.columns:
        df['rating'] = pd.Categorical(df['rating'])
        print(f"  • rating → category")
    
    return df


def create_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Crée des variables dérivées utiles pour l'analyse.
    
    Features créées:
    - duration_value: durée en nombre
    - duration_type: min ou Season
    - date_added_clean: date convertie en datetime
    - year_added: année d'ajout
    - month_added: mois d'ajout
    - content_age: ancienneté du contenu
    - num_directors: nombre de directeurs
    - num_actors: nombre d'acteurs
    
    Parameters:
    -----------
    df : pd.DataFrame
        DataFrame original
    
    Returns:
    --------
    pd.DataFrame
        DataFrame avec nouvelles variables
    """
    
    df = df.copy()
    
    # Extraire la durée en nombre
    df['duration_value'] = df['duration'].str.extract(r'(\d+)').astype('int32')
    print(f"  • duration_value: durée en nombres")
    
    # Type de durée
    df['duration_type'] = df['duration'].str.extract(r'(min|Season)')
    print(f"  • duration_type: min ou Season")
    
    # Convertir date_added en datetime
    df['date_added_clean'] = pd.to_datetime(df['date_added'], errors='coerce')
    print(f"  • date_added_clean: conversion en datetime")
    
    # Année et mois d'ajout
    df['year_added'] = df['date_added_clean'].dt.year
    df['month_added'] = df['date_added_clean'].dt.month
    print(f"  • year_added, month_added: extraction année/mois")
    
    # Ancienneté du contenu
    current_year = 2023
    df['content_age'] = current_year - df['release_year']
    print(f"  • content_age: ancienneté du contenu")
    
    # Nombre de directeurs (approx. par comptage de virgules + 1)
    df['num_directors'] = df['director'].apply(
        lambda x: len(str(x).split(',')) if x != 'Unknown' else 0
    )
    print(f"  • num_directors: nombre de réalisateurs")
    
    # Nombre d'acteurs
    df['num_actors'] = df['cast'].apply(
        lambda x: len(str(x).split(',')) if x != 'Unknown' else 0
    )
    print(f"  • num_actors: nombre d'acteurs")
    
    return df


def clean_netflix_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Pipeline complet de nettoyage des données Netflix.
    Combine tous les traitements:
    1. Gestion des valeurs manquantes
    2. Suppression des doublons
    3. Normalisation des types
    4. Création de variables dérivées
    
    Parameters:
    -----------
    df : pd.DataFrame
        Dataset brut
    
    Returns:
    --------
    pd.DataFrame
        Dataset nettoyé et enrichi
    """
    
    print("\n" + "="*70)
    print("🧹 NETTOYAGE DES DONNÉES NETFLIX")
    print("="*70)
    
    print(f"\nState initial: {df.shape[0]} lignes × {df.shape[1]} colonnes")
    
    # Étape 1: Valeurs manquantes
    print("\n✂️  Étape 1: Gestion des valeurs manquantes")
    df = handle_missing_values(df)
    
    # Étape 2: Doublons
    print("\n🔁 Étape 2: Suppression des doublons")
    df = remove_duplicates(df)
    print(f"  Après nettoyage: {df.shape[0]} lignes")
    
    # Étape 3: Normalisation des types
    print("\n🔧 Étape 3: Normalisation des types de données")
    df = normalize_dtypes(df)
    
    # Étape 4: Variables dérivées
    print("\n➕ Étape 4: Création de variables dérivées")
    df = create_derived_features(df)
    
    print("\n" + "="*70)
    print(f"✅ Nettoyage terminé: {df.shape[0]} lignes × {df.shape[1]} colonnes")
    print("="*70 + "\n")
    
    return df


def get_data_quality_report(df: pd.DataFrame) -> dict:
    """
    Génère un rapport de qualité des données.
    
    Returns:
    --------
    dict
        Rapport avec les métriques de qualité
    """
    
    report = {
        'total_records': len(df),
        'total_columns': len(df.columns),
        'missing_values': df.isnull().sum().sum(),
        'duplicate_rows': df.duplicated().sum(),
        'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024**2
    }
    
    return report
