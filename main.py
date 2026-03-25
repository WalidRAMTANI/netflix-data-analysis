"""
Script Principal - Pipeline Complet d'Analyse Netflix
Exécute l'ensemble du processus: chargement, nettoyage, analyse, visualisations
"""

import sys
import os

# Ajouter src au chemin Python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.data_loader import create_netflix_dataset, save_dataset
from src.data_cleaner import clean_netflix_data, get_data_quality_report
from src.analyzer import NetflixAnalyzer, get_insights
from src.visualizer import NetflixVisualizer

def main():
    """Fonction principale - Pipeline complet"""
    
    print("\n" + "="*80)
    print("🎬 NETFLIX DATA ANALYSIS - PIPELINE COMPLET")
    print("="*80 + "\n")
    
    # ============= ÉTAPE 1: CRÉATION/CHARGEMENT DES DONNÉES =============
    print("📥 ÉTAPE 1: Création des Données\n")
    print("-" * 80)
    
    df_raw = create_netflix_dataset(n_records=8800)
    print(f"\n✅ Dataset créé avec succès!")
    print(f"   Dimensions: {df_raw.shape[0]} lignes × {df_raw.shape[1]} colonnes")
    print(f"   Colonnes: {', '.join(df_raw.columns.tolist())}")
    
    # Sauvegarder le dataset brut
    os.makedirs('data/raw', exist_ok=True)
    save_dataset(df_raw, 'data/raw/netflix_raw.csv')
    
    # ============= ÉTAPE 2: NETTOYAGE DES DONNÉES =============
    print("\n\n" + "="*80)
    print("🧹 ÉTAPE 2: Nettoyage et Prétraitement")
    print("="*80)
    
    df_clean = clean_netflix_data(df_raw)
    
    # Générer un rapport de qualité
    print("\n📊 Rapport de Qualité des Données:")
    print("-" * 80)
    report = get_data_quality_report(df_clean)
    for key, value in report.items():
        print(f"  • {key}: {value}")
    
    # Sauvegarder le dataset nettoyé
    os.makedirs('data/processed', exist_ok=True)
    save_dataset(df_clean, 'data/processed/netflix_cleaned.csv')
    
    # ============= ÉTAPE 3: ANALYSE EXPLORATOIRE =============
    print("\n\n" + "="*80)
    print("📊 ÉTAPE 3: Analyse Exploratoire (EDA)")
    print("="*80)
    
    analyzer = NetflixAnalyzer(df_clean)
    summary = analyzer.generate_full_report()
    
    # Afficher les résultats clés
    print("\n🎬 RÉSULTATS CLÉS:")
    print("-" * 80)
    
    print("\n📽️ Distribution des Types de Contenu:")
    for content_type, count in summary['content_type']['type_counts'].items():
        pct = summary['content_type']['type_percentage'][content_type]
        print(f"  • {content_type}: {count} ({pct}%)")
    
    print("\n🎭 Top 5 Genres:")
    for idx, row in summary['genre'].head(5).iterrows():
        print(f"  • {row['Genre']}: {int(row['Nombre'])} ({row['Pourcentage']}%)")
    
    print("\n🌍 Top 5 Pays:")
    for idx, row in summary['country'].head(5).iterrows():
        print(f"  • {row['Pays']}: {int(row['Nombre'])} ({row['Pourcentage']}%)")
    
    print("\n⏱️ Durée Moyenne:")
    print(f"  • Films: {summary['duration']['movies']['mean']:.1f} minutes")
    print(f"  • Séries: {summary['duration']['shows']['mean']:.1f} saisons")
    
    # ============= ÉTAPE 4: EXTRACTION DES INSIGHTS =============
    print("\n\n" + "="*80)
    print("💡 ÉTAPE 4: Insights et Recommandations")
    print("="*80 + "\n")
    
    insights = get_insights(analyzer)
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}\n")
    
    # ============= ÉTAPE 5: VISUALISATIONS =============
    print("\n" + "="*80)
    print("📊 ÉTAPE 5: Génération des Visualisations")
    print("="*80)
    
    visualizer = NetflixVisualizer(df_clean, output_dir='visualizations')
    visualizer.generate_all_visualizations()
    
    # ============= RÉSUMÉ FINAL =============
    print("\n" + "="*80)
    print("✨ PIPELINE COMPLET EXÉCUTÉ AVEC SUCCÈS!")
    print("="*80)
    
    print("\n📁 Fichiers générés:")
    print("  ✅ data/raw/netflix_raw.csv - Dataset brut")
    print("  ✅ data/processed/netflix_cleaned.csv - Dataset nettoyé")
    print("  ✅ visualizations/01_*.png à 07_*.png - 7 graphiques")
    
    print("\n🚀 Prochaines étapes:")
    print("  1. Lancer le dashboard: streamlit run dashboard.py")
    print("  2. Consulter les notebooks Jupyter pour une analyse détaillée")
    print("  3. Adapter le code pour vos propres données Netflix")
    
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Erreur: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
