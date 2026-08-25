import pandas as pd
from pathlib import Path
import streamlit as st


PARQUET_PATH = (Path(__file__).resolve().parent / "data" / "output" / "most_streamed_spotify_2025.parquet")

@st.cache_data(show_spinner='Lendo dados do Parquet...')
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_parquet(PARQUET_PATH)
    return df

def filter_data(df:pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Filtros")

    rank_range = st.sidebar.slider("Faixa de Rank", 1, 730, (1, 730))

    artist_options = sorted(df['artist'].unique().tolist())
    select_artist = st.sidebar.multiselect(
        "Artistas",
        options=artist_options,
        default=artist_options
    )

    type_options = sorted(df['artist_type'].unique().tolist())
    select_type = st.sidebar.multiselect(
        "Tipo",
        options=type_options,
        default=type_options
    )

    return df[
        df['rank'].between(rank_range[0], rank_range[1])
        & df['artist'].isin(select_artist)
        & df['artist_type'].isin(select_type)
    ]

def format_int(value: int) -> str:
    return f"{value:,}".replace(",", ".")

def main() -> None:
    st.set_page_config(
        page_title="Most Streamed Spotify 2025 - Painel ETL",
        page_icon="🎵",
        layout="wide"
    )

    st.title('🎵 Dashboard ETL em Lote - Most Streamed Spotify 2025')
    st.markdown(
        """
        Projeto de Engenharia de Dados com fluxo ETL em lote (batch):
        **Extração -> Validação -> Tratamento -> Transformação -> Carga (Parquet) -> Análise**.
        """
    )

    df = load_data(PARQUET_PATH)
    filtered_df = filter_data(df)

    if filtered_df.empty:
        st.warning("Nenhum dado encontrado com os filtros aplicados.")
        st.stop()

    st.subheader('Resumo Geral')
    col1, col2, col3, col4, col5 = st.columns(5)

    total_artists = len(filtered_df['artist'].unique())
    total_solo = len(filtered_df[filtered_df['artist_type'] == 'Solo'])
    total_collab = len(filtered_df[filtered_df['artist_type'] == 'Collaboration'])
    avg_streams = int(filtered_df['spotify_streams_total'].mean())
    avg_daily = int(filtered_df['daily_streams'].mean())

    col1.metric("Total de Artistas", format_int(total_artists))
    col2.metric("Total de Solos", total_solo)
    col3.metric("Total de Colaborações", total_collab)
    col4.metric("Média de Streams Totais", format_int(avg_streams))
    col5.metric("Média de Streams Diários", format_int(avg_daily))

    tab_musicas, tab_artistas, tab_tipos = st.tabs(
        ['Músicas', 'Artistas', 'Solo vs Colaboração']
    )

    with tab_musicas:
        musicas = (
            filtered_df.sort_values('spotify_streams_total', ascending=False)
            .set_index('track')
        )

        chart_col1, chart_col2 = st.columns(2)

        chart_col1.bar_chart(musicas['spotify_streams_total'], use_container_width=True)
        chart_col2.bar_chart(musicas['daily_streams'], use_container_width=True)
        st.dataframe(musicas[[
                "artist",
                "rank",
                "spotify_streams_total",
                "daily_streams",
                "daily_streams_rank"
            ]], use_container_width=True)

    with tab_artistas:
        artistas = (
            filtered_df.groupby('artist', as_index=True)
            .agg(
                total_tracks=("track", "count"),
                total_streams=("spotify_streams_total", "sum"),
                avg_streams=("spotify_streams_total", "mean"),
                avg_daily_streams=("daily_streams", "mean")
            )
            .sort_values('total_streams', ascending=False)
            .round(2)
            .rename(
                columns={
                    "total_tracks": "Total de músicas",
                    "total_streams": "Streams totais",
                    "avg_streams": "Média de streams",
                    "avg_daily_streams": "Média de streams diários"
                }
            )
        )

        chart_col1, chart_col2 = st.columns(2)

        chart_col1.bar_chart(artistas['Total de músicas'], use_container_width=True)
        chart_col2.bar_chart(artistas['Streams totais'], use_container_width=True)
        st.dataframe(artistas, use_container_width=True)

    with tab_tipos:
        tipos = (
            filtered_df.groupby('artist_type', as_index=True)
            .agg(
                total_tracks=("track", "count"),
                avg_streams=("spotify_streams_total", "mean"),
                avg_daily_streams=("daily_streams", "mean")
            )
            .round(2)
            .rename(
                columns={
                    "total_tracks": "Total de músicas",
                    "avg_streams": "Média de streams",
                    "avg_daily_streams": "Média de streams diários"
                }
            )
        )

        chart_col1, chart_col2 = st.columns(2)

        chart_col1.bar_chart(tipos['Total de músicas'], use_container_width=True)
        chart_col2.bar_chart(tipos['Média de streams'], use_container_width=True)
        st.dataframe(tipos, use_container_width=True)

if __name__ == "__main__":
    main()
