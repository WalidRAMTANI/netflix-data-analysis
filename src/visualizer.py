"""
Module de Visualisation
Crée des graphiques professionnels avec Matplotlib et Seaborn
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple
import os


class NetflixVisualizer:
    """Classe pour créer des visualisations Netflix"""
    
    def __init__(self, df: pd.DataFrame, output_dir: str = '../visualizations'):
        """
        Initialize le visualiseur.
        
        Parameters:
        -----------
        df : pd.DataFrame
            DataFrame Netflix nettoyé
        output_dir : str
            Répertoire pour sauvegarder les graphiques
        """
        self.df = df
        self.output_dir = output_dir
        
        # Créer le répertoire s'il n'existe pas
        os.makedirs(output_dir, exist_ok=True)
        
        # Configuration de style
        plt.style.use('seaborn-v0_8-darkgrid')
        sns.set_palette("husl")
    
    def plot_content_type_distribution(self) -> None:
        """Visualise la distribution des types de contenu"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Pie chart
        type_counts = self.df['type'].value_counts()
        colors = ['#FF6B6B', '#4ECDC4']
        axes[0].pie(type_counts, labels=type_counts.index, autopct='%1.1f%%',
                   colors=colors, startangle=90, textprops={'fontsize': 11, 'weight': 'bold'})
        axes[0].set_title('Distribution des Types de Contenu', fontsize=13, weight='bold')
        
        # Bar chart
        type_counts.plot(kind='bar', ax=axes[1], color=colors)
        axes[1].set_title('Nombre de Contenus par Type', fontsize=13, weight='bold')
        axes[1].set_xlabel('Type', fontsize=11)
        axes[1].set_ylabel('Nombre', fontsize=11)
        axes[1].set_xticklabels(axes[1].get_xticklabels(), rotation=0)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/01_content_type_distribution.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 01_content_type_distribution.png")
        plt.close()
    
    def plot_top_genres(self, top_n: int = 10) -> None:
        """Visualise les genres les plus populaires"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        top_genres = self.df['listed_in'].value_counts().head(top_n)
        colors = sns.color_palette("husl", len(top_genres))
        
        top_genres.plot(kind='barh', ax=ax, color=colors)
        ax.set_xlabel('Nombre de Contenus', fontsize=11)
        ax.set_ylabel('Genre', fontsize=11)
        ax.set_title(f'Top {top_n} Genres sur Netflix', fontsize=13, weight='bold')
        ax.invert_yaxis()
        
        # Ajouter les valeurs sur les barres
        for i, v in enumerate(top_genres):
            ax.text(v + 10, i, str(v), va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/02_top_genres.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 02_top_genres.png")
        plt.close()
    
    def plot_top_countries(self, top_n: int = 10) -> None:
        """Visualise les pays producteurs principaux"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        top_countries = self.df['country'].value_counts().head(top_n)
        colors = sns.color_palette("coolwarm", len(top_countries))
        
        top_countries.plot(kind='barh', ax=ax, color=colors)
        ax.set_xlabel('Nombre de Contenus', fontsize=11)
        ax.set_ylabel('Pays', fontsize=11)
        ax.set_title(f'Top {top_n} Pays Producteurs', fontsize=13, weight='bold')
        ax.invert_yaxis()
        
        # Ajouter les valeurs
        for i, v in enumerate(top_countries):
            ax.text(v + 5, i, str(v), va='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/03_top_countries.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 03_top_countries.png")
        plt.close()
    
    def plot_release_year_trend(self) -> None:
        """Visualise la tendance des années de sortie"""
        fig, ax = plt.subplots(figsize=(14, 6))
        
        content_by_year = self.df.groupby('release_year')['show_id'].count()
        
        ax.plot(content_by_year.index, content_by_year.values, marker='o', 
               linewidth=2.5, markersize=4, color='#FF6B6B')
        ax.fill_between(content_by_year.index, content_by_year.values, alpha=0.3, color='#FF6B6B')
        
        ax.set_xlabel('Année de Sortie', fontsize=11)
        ax.set_ylabel('Nombre de Contenus', fontsize=11)
        ax.set_title('Tendance: Contenu par Année de Sortie', fontsize=13, weight='bold')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/04_release_year_trend.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 04_release_year_trend.png")
        plt.close()
    
    def plot_duration_distribution(self) -> None:
        """Visualise la distribution des durées"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Films
        movies = self.df[self.df['type'] == 'Movie']['duration_value']
        axes[0].hist(movies, bins=30, color='#FF6B6B', edgecolor='black', alpha=0.7)
        axes[0].set_xlabel('Durée (minutes)', fontsize=11)
        axes[0].set_ylabel('Nombre de Films', fontsize=11)
        axes[0].set_title('Distribution des Durées - Films', fontsize=12, weight='bold')
        axes[0].axvline(movies.mean(), color='red', linestyle='--', linewidth=2, label=f'Moyenne: {movies.mean():.0f} min')
        axes[0].legend()
        
        # Séries
        shows = self.df[self.df['type'] == 'TV Show']['duration_value']
        axes[1].hist(shows, bins=10, color='#4ECDC4', edgecolor='black', alpha=0.7)
        axes[1].set_xlabel('Nombre de Saisons', fontsize=11)
        axes[1].set_ylabel('Nombre de Séries', fontsize=11)
        axes[1].set_title('Distribution des Saisons - Séries', fontsize=12, weight='bold')
        axes[1].axvline(shows.mean(), color='teal', linestyle='--', linewidth=2, label=f'Moyenne: {shows.mean():.1f} saisons')
        axes[1].legend()
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/05_duration_distribution.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 05_duration_distribution.png")
        plt.close()
    
    def plot_rating_distribution(self) -> None:
        """Visualise la distribution des classifications"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        rating_counts = self.df['rating'].value_counts()
        colors = sns.color_palette("Set2", len(rating_counts))
        
        rating_counts.plot(kind='bar', ax=ax, color=colors)
        ax.set_xlabel('Classification d\'Âge', fontsize=11)
        ax.set_ylabel('Nombre de Contenus', fontsize=11)
        ax.set_title('Distribution des Classifications d\'Âge', fontsize=13, weight='bold')
        ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
        
        # Ajouter les valeurs
        for i, v in enumerate(rating_counts):
            ax.text(i, v + 20, str(v), ha='center', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/06_rating_distribution.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 06_rating_distribution.png")
        plt.close()
    
    def plot_content_age_vs_rating(self) -> None:
        """Visualise l'ancienneté du contenu par classification"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        data_for_box = [self.df[self.df['rating'] == r]['content_age'].values 
                       for r in self.df['rating'].cat.categories]
        
        bp = ax.boxplot(data_for_box, labels=self.df['rating'].cat.categories,
                       patch_artist=True)
        
        for patch, color in zip(bp['boxes'], sns.color_palette("Set2", len(bp['boxes']))):
            patch.set_facecolor(color)
        
        ax.set_xlabel('Classification d\'Âge', fontsize=11)
        ax.set_ylabel('Ancienneté du Contenu (années)', fontsize=11)
        ax.set_title('Ancienneté du Contenu par Classification', fontsize=13, weight='bold')
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/07_content_age_by_rating.png', dpi=300, bbox_inches='tight')
        print("✅ Graphique sauvegardé: 07_content_age_by_rating.png")
        plt.close()
    
    def generate_all_visualizations(self) -> None:
        """Génère tous les graphiques"""
        print("\n" + "="*70)
        print("📊 GÉNÉRATION DES VISUALISATIONS")
        print("="*70 + "\n")
        
        self.plot_content_type_distribution()
        self.plot_top_genres()
        self.plot_top_countries()
        self.plot_release_year_trend()
        self.plot_duration_distribution()
        self.plot_rating_distribution()
        self.plot_content_age_vs_rating()
        
        print("\n" + "="*70)
        print("✅ Toutes les visualisations ont été générées!")
        print("="*70 + "\n")
