"""
Module d'Analyse Exploratoire
Contient les fonctions pour l'EDA et l'analyse statistique des données Netflix
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple


class NetflixAnalyzer:
    """Classe pour l'analyse des données Netflix"""
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize l'analyseur.
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame Netflix nettoyé
        """
        self.df = df
        self.summary = {}
    
    def content_type_analysis(self) -> Dict:
        """Analyse la distribution des types de contenu"""
        analysis = {
            'type_counts': self.df['type'].value_counts().to_dict(),
            'type_percentage': (self.df['type'].value_counts() / len(self.df) * 100).round(2).to_dict(),
            'total_movies': (self.df['type'] == 'Movie').sum(),
            'total_shows': (self.df['type'] == 'TV Show').sum(),
        }
        return analysis
    
    def genre_analysis(self) -> pd.DataFrame:
        """Analyse les genres principaux"""
        genre_dist = self.df['listed_in'].value_counts().head(10)
        genre_percent = (genre_dist / len(self.df) * 100).round(2)
        
        return pd.DataFrame({
            'Genre': genre_dist.index,
            'Nombre': genre_dist.values,
            'Pourcentage': genre_percent.values
        }).reset_index(drop=True)
    
    def country_analysis(self) -> pd.DataFrame:
        """Analyse les pays producteurs"""
        country_dist = self.df['country'].value_counts().head(10)
        country_percent = (country_dist / len(self.df) * 100).round(2)
        
        return pd.DataFrame({
            'Pays': country_dist.index,
            'Nombre': country_dist.values,
            'Pourcentage': country_percent.values
        }).reset_index(drop=True)
    
    def rating_analysis(self) -> pd.DataFrame:
        """Analyse les classifications d'âge"""
        rating_dist = self.df['rating'].value_counts()
        rating_percent = (rating_dist / len(self.df) * 100).round(2)
        
        return pd.DataFrame({
            'Rating': rating_dist.index,
            'Nombre': rating_dist.values,
            'Pourcentage': rating_percent.values
        }).reset_index(drop=True)
    
    def release_year_analysis(self) -> Dict:
        """Analyse les années de sortie"""
        analysis = {
            'min_year': int(self.df['release_year'].min()),
            'max_year': int(self.df['release_year'].max()),
            'mean_year': round(self.df['release_year'].mean(), 1),
            'median_year': int(self.df['release_year'].median()),
            'std_year': round(self.df['release_year'].std(), 1)
        }
        return analysis
    
    def duration_analysis(self) -> Dict:
        """Analyse la durée du contenu"""
        movies = self.df[self.df['type'] == 'Movie']
        shows = self.df[self.df['type'] == 'TV Show']
        
        analysis = {
            'movies': {
                'min': int(movies['duration_value'].min()),
                'max': int(movies['duration_value'].max()),
                'mean': round(movies['duration_value'].mean(), 1),
                'median': int(movies['duration_value'].median())
            },
            'shows': {
                'min': int(shows['duration_value'].min()),
                'max': int(shows['duration_value'].max()),
                'mean': round(shows['duration_value'].mean(), 1),
                'median': int(shows['duration_value'].median())
            }
        }
        return analysis
    
    def temporal_analysis(self) -> Dict:
        """Analyse les tendances temporelles"""
        # Contenu par année de sortie
        by_release = self.df.groupby('release_year')['show_id'].count()
        
        # Contenu ajouté par année
        by_added = self.df.groupby('year_added')['show_id'].count()
        
        analysis = {
            'content_by_release_year': by_release.to_dict(),
            'content_by_added_year': by_added.dropna().to_dict(),
            'peak_release_year': int(by_release.idxmax()),
            'peak_added_year': int(by_added.idxmax())
        }
        return analysis
    
    def collaboration_analysis(self) -> Dict:
        """Analyse les collaborations (directeurs, acteurs)"""
        movies = self.df[self.df['type'] == 'Movie']
        shows = self.df[self.df['type'] == 'TV Show']
        
        analysis = {
            'avg_directors_movie': round(movies['num_directors'].mean(), 2),
            'avg_directors_show': round(shows['num_directors'].mean(), 2),
            'avg_actors_movie': round(movies['num_actors'].mean(), 2),
            'avg_actors_show': round(shows['num_actors'].mean(), 2),
        }
        return analysis
    
    def generate_full_report(self) -> Dict:
        """Génère un rapport complet d'analyse"""
        print("\n" + "="*70)
        print("📊 RAPPORT D'ANALYSE EXPLORATOIRE (EDA)")
        print("="*70)
        
        self.summary = {
            'content_type': self.content_type_analysis(),
            'genre': self.genre_analysis(),
            'country': self.country_analysis(),
            'rating': self.rating_analysis(),
            'release_year': self.release_year_analysis(),
            'duration': self.duration_analysis(),
            'temporal': self.temporal_analysis(),
            'collaboration': self.collaboration_analysis()
        }
        
        print("\n✅ Rapport d'analyse généré")
        return self.summary


def get_insights(analyzer: NetflixAnalyzer) -> List[str]:
    """
    Extrait les insights clés de l'analyse.
    
    Parameters:
    -----------
    analyzer : NetflixAnalyzer
        Instance de l'analyseur
    
    Returns:
    --------
    List[str]
        Liste des insights clés
    """
    
    insights = []
    summary = analyzer.summary
    
    # Insight 1: Ratio films/séries
    movie_pct = summary['content_type']['type_percentage']['Movie']
    insights.append(f"📽️ {movie_pct}% du contenu sont des films, {100-movie_pct}% des séries")
    
    # Insight 2: Genre dominant
    top_genre = summary['genre'].iloc[0]['Genre']
    top_genre_pct = summary['genre'].iloc[0]['Pourcentage']
    insights.append(f"🎭 Le genre dominant est {top_genre} ({top_genre_pct}%)")
    
    # Insight 3: Pays leader
    top_country = summary['country'].iloc[0]['Pays']
    top_country_count = summary['country'].iloc[0]['Nombre']
    insights.append(f"🌍 {top_country} est le leader avec {top_country_count} productions")
    
    # Insight 4: Tendance temporelle
    peak_year = summary['temporal']['peak_release_year']
    insights.append(f"📈 Année de production la plus productive: {peak_year}")
    
    # Insight 5: Durée moyenne
    avg_movie_duration = summary['duration']['movies']['mean']
    avg_show_seasons = summary['duration']['shows']['mean']
    insights.append(f"⏱️ Films: ~{avg_movie_duration:.0f} min | Séries: ~{avg_show_seasons:.1f} saisons en moyenne")
    
    return insights
