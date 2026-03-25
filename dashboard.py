"""
Dashboard Interactif Netflix avec Streamlit
Application web interactive pour l'exploration des données Netflix
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from src.data_loader import create_netflix_dataset, save_dataset
from src.data_cleaner import clean_netflix_data
from src.analyzer import NetflixAnalyzer, get_insights
import warnings

warnings.filterwarnings('ignore')

# Configuration de la page
st.set_page_config(
    page_title="Netflix Data Analysis 📊",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
st.markdown("""
    <style>
    .main { padding: 0rem 1rem; }
    .metric-card { 
        background-color: #f0f2f6; 
        padding: 20px; 
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# ============= TITRE PRINCIPAL =============
st.title("🎬 Analyse des Données Netflix")
st.markdown("---")

st.markdown("""
### 📊 Bienvenue sur le Dashboard d'Analyse Netflix!
Explorez les tendances des contenus Netflix, découvrez les genres populaires, 
les pays producteurs, et bien d'autres insights intéressants.
""")

# ============= CHARGEMENT DES DONNÉES =============
@st.cache_data
def load_data():
    """Charge et nettoie les données"""
    df_raw = create_netflix_dataset(n_records=8800)
    df_clean = clean_netflix_data(df_raw)
    return df_raw, df_clean

# Charger les données
df_raw, df = load_data()

# ============= SIDEBAR =============
st.sidebar.title("⚙️ Contrôles")
st.sidebar.markdown("---")

# Sélection de la section
section = st.sidebar.radio(
    "Sélectionnez une section:",
    ["📈 Aperçu Global", 
     "🎭 Analyse Détaillée",
     "📊 Visualisations Interactives",
     "💡 Insights & Recommandations",
     "�� Données Brutes"]
)

st.sidebar.markdown("---")

# Filtres
st.sidebar.subheader("🔍 Filtres")
selected_type = st.sidebar.multiselect(
    "Type de contenu:",
    options=df['type'].unique(),
    default=df['type'].unique()
)

selected_rating = st.sidebar.multiselect(
    "Classification d'âge:",
    options=sorted(df['rating'].unique()),
    default=sorted(df['rating'].unique())[:5]
)

selected_country = st.sidebar.multiselect(
    "Pays de production:",
    options=sorted(df['country'].unique()),
    default=sorted(df['country'].unique())[:5]
)

# Filtrer les données
df_filtered = df[
    (df['type'].isin(selected_type)) &
    (df['rating'].isin(selected_rating)) &
    (df['country'].isin(selected_country))
]

# ============= SECTION 1: APERÇU GLOBAL =============
if section == "📈 Aperçu Global":
    st.header("📈 Vue d'Ensemble")
    
    # Métriques principales
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total de Contenus", len(df_filtered), 
                 delta=len(df_filtered) - len(df_raw), delta_color="off")
    
    with col2:
        movies = (df_filtered['type'] == 'Movie').sum()
        st.metric("Films", movies)
    
    with col3:
        shows = (df_filtered['type'] == 'TV Show').sum()
        st.metric("Séries TV", shows)
    
    with col4:
        countries = df_filtered['country'].nunique()
        st.metric("Pays", countries)
    
    st.markdown("---")
    
    # Graphiques principaux
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribution des types
        type_dist = df_filtered['type'].value_counts()
        fig = px.pie(
            values=type_dist.values,
            names=type_dist.index,
            title="Distribution des Types de Contenu",
            color_discrete_sequence=["#FF6B6B", "#4ECDC4"]
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Top genres
        top_genres = df_filtered['listed_in'].value_counts().head(8)
        fig = px.bar(
            x=top_genres.values,
            y=top_genres.index,
            orientation='h',
            title="Top 8 Genres",
            labels={'x': 'Nombre', 'y': 'Genre'},
            color=top_genres.values,
            color_continuous_scale='Viridis'
        )
        fig.update_yaxes(categoryorder='total ascending')
        st.plotly_chart(fig, use_container_width=True)
    
    # Tendance temporelle
    st.markdown("### 📅 Tendance Temporelle")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Contenu par année de sortie
        by_year = df_filtered.groupby('release_year')['show_id'].count()
        fig = px.line(
            x=by_year.index,
            y=by_year.values,
            title="Contenu par Année de Sortie",
            labels={'x': 'Année', 'y': 'Nombre de Contenus'},
            markers=True
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Contenu par année ajoutée
        by_added = df_filtered.dropna(subset=['year_added']).groupby('year_added')['show_id'].count()
        fig = px.bar(
            x=by_added.index,
            y=by_added.values,
            title="Contenu Ajouté par Année",
            labels={'x': 'Année', 'y': 'Nombre'},
            color=by_added.values,
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)

# ============= SECTION 2: ANALYSE DÉTAILLÉE =============
elif section == "🎭 Analyse Détaillée":
    st.header("🎭 Analyse Détaillée")
    
    # Créer un analyseur
    analyzer = NetflixAnalyzer(df_filtered)
    summary = analyzer.generate_full_report()
    
    # Afficher les résultats
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📽️ Analyse par Type")
        for key, value in summary['content_type']['type_percentage'].items():
            st.write(f"**{key}**: {value}%")
    
    with col2:
        st.subheader("🎬 Année de Sortie")
        stats = summary['release_year']
        st.write(f"**Min**: {stats['min_year']}")
        st.write(f"**Max**: {stats['max_year']}")
        st.write(f"**Moyenne**: {stats['mean_year']}")
        st.write(f"**Médiane**: {stats['median_year']}")
    
    st.markdown("---")
    
    # Genres et Pays
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎭 Top Genres")
        st.dataframe(summary['genre'].head(10), use_container_width=True)
    
    with col2:
        st.subheader("🌍 Top Pays")
        st.dataframe(summary['country'].head(10), use_container_width=True)
    
    st.markdown("---")
    
    # Durée
    st.subheader("⏱️ Analyse de la Durée")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Films (minutes)**")
        movie_stats = summary['duration']['movies']
        st.write(f"- Min: {movie_stats['min']}")
        st.write(f"- Max: {movie_stats['max']}")
        st.write(f"- Moyenne: {movie_stats['mean']:.1f}")
        st.write(f"- Médiane: {movie_stats['median']}")
    
    with col2:
        st.write("**Séries (saisons)**")
        show_stats = summary['duration']['shows']
        st.write(f"- Min: {show_stats['min']}")
        st.write(f"- Max: {show_stats['max']}")
        st.write(f"- Moyenne: {show_stats['mean']:.1f}")
        st.write(f"- Médiane: {show_stats['median']}")

# ============= SECTION 3: VISUALISATIONS INTERACTIVES =============
elif section == "📊 Visualisations Interactives":
    st.header("📊 Visualisations Interactives")
    
    chart_type = st.selectbox(
        "Sélectionnez un type de visualisation:",
        ["Durée par Type",
         "Rating vs Ancienneté",
         "Corrélation Numériques",
         "Distribution des Durées"]
    )
    
    if chart_type == "Durée par Type":
        fig = px.box(
            df_filtered,
            x='type',
            y='duration_value',
            color='type',
            title="Durée par Type de Contenu",
            labels={'duration_value': 'Durée', 'type': 'Type'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "Rating vs Ancienneté":
        fig = px.scatter(
            df_filtered.sample(min(500, len(df_filtered))),
            x='release_year',
            y='content_age',
            color='rating',
            size='duration_value',
            title="Release Year vs Content Age",
            labels={'release_year': 'Année de Sortie', 'content_age': 'Ancienneté'},
            hover_data=['title', 'duration_value']
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "Distribution des Durées":
        fig = px.histogram(
            df_filtered,
            x='duration_value',
            nbins=30,
            color='type',
            title="Distribution des Durées",
            labels={'duration_value': 'Durée'},
            barmode='overlay'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "Corrélation Numériques":
        numeric_cols = ['release_year', 'duration_value', 'content_age', 
                       'num_directors', 'num_actors']
        corr_matrix = df_filtered[numeric_cols].corr()
        
        fig = px.imshow(
            corr_matrix,
            title="Matrice de Corrélation",
            color_continuous_scale='RdBu',
            zmin=-1, zmax=1,
            aspect='auto'
        )
        st.plotly_chart(fig, use_container_width=True)

# ============= SECTION 4: INSIGHTS & RECOMMANDATIONS =============
elif section == "💡 Insights & Recommandations":
    st.header("💡 Insights et Recommandations")
    
    analyzer = NetflixAnalyzer(df_filtered)
    summary = analyzer.generate_full_report()
    insights = get_insights(analyzer)
    
    st.subheader("🎯 Insights Clés")
    for i, insight in enumerate(insights, 1):
        st.info(f"{i}. {insight}")
    
    st.markdown("---")
    
    st.subheader("📋 Recommandations Stratégiques")
    
    recommendations = [
        "🎬 **Contenu Mixte**: Maintenir un équilibre entre films et séries pour toucher différents segments d'audience.",
        "🎭 **Genres Populaires**: Investir davantage dans les genres Drama et Comedy qui sont les plus demandés.",
        "🌍 **Diversification Géographique**: Continuer à produire du contenu des pays leaders tout en explorant de nouveaux marchés.",
        "⭐ **Classification Variée**: Proposer une gamme de contenus pour tous les âges pour maximiser la portée.",
        "📈 **Contenu Récent**: Ajouter régulièrement du contenu récent pour maintenir l'engagement des utilisateurs.",
        "⏱️ **Durée Optimale**: Adapter la durée aux attentes (films: 90-120 min, séries: 2-3 saisons)."
    ]
    
    for rec in recommendations:
        st.write(rec)

# ============= SECTION 5: DONNÉES BRUTES =============
else:  # "📋 Données Brutes"
    st.header("📋 Données Brutes")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"Nombre de lignes: {len(df_filtered)}")
    
    with col2:
        st.subheader(f"Nombre de colonnes: {len(df_filtered.columns)}")
    
    st.markdown("---")
    
    # Options d'affichage
    if st.checkbox("Afficher les données brutes"):
        st.dataframe(df_filtered, use_container_width=True)
    
    if st.checkbox("Afficher les statistiques"):
        st.write(df_filtered.describe())
    
    # Téléchargement
    csv = df_filtered.to_csv(index=False)
    st.download_button(
        label="📥 Télécharger les données (CSV)",
        data=csv,
        file_name="netflix_data.csv",
        mime="text/csv"
    )

# ============= FOOTER =============
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #888;'>
    <p>📊 Netflix Data Analysis Dashboard | Créé avec Streamlit & Plotly</p>
    <p>Données générées synthétiquement pour la démonstration</p>
</div>
""", unsafe_allow_html=True)
