import streamlit as st
import urllib.request
import json
import ssl

# വെബ് പേജിന്റെ ലേഔട്ട് വൈഡ് സ്ക്രീൻ ആക്കുന്നു
st.set_page_config(layout="wide", page_title="Movie Time")

# സെർവർ സെക്യൂരിറ്റി കൺടെക്സ്റ്റ് സെറ്റ് ചെയ്യുന്നു
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# TMDB API Key
API_KEY = "8265bd1679663a7ea12ac168da84d2e8"

# Netflix Style - പ്രൊഫഷണൽ CSS ഡിസൈൻ
st.markdown("""
    <style>
    .stApp {
        background-color: #141414;
        color: #FFFFFF;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    .movie-row-card {
        background-color: #181818;
        border-radius: 6px;
        padding: 10px;
        text-align: center;
        transition: transform 0.3s ease-in-out;
        box-shadow: 0 4px 8px rgba(0,0,0,0.5);
    }
    .movie-row-card:hover {
        transform: scale(1.08);
        box-shadow: 0 10px 20px rgba(0,0,0,0.8);
    }
    .movie-row-card img {
        width: 100%;
        border-radius: 4px;
        height: auto;
    }
    .movie-row-title {
        font-size: 13px !important;
        font-weight: bold !important;
        color: #FFFFFF !important;
        margin-top: 8px;
        text-overflow: ellipsis;
        white-space: nowrap;
        overflow: hidden;
    }
    .movie-row-meta {
        font-size: 11px;
        color: #AAAAAA;
        margin-top: 4px;
    }
    .rating-star {
        color: #FFAD1F;
        font-weight: bold;
    }
    .hero-banner {
        background: linear-gradient(rgba(0,0,0,0.4), rgba(20,20,20,1)), url('https://unsplash.com');
        background-size: cover;
        background-position: center;
        padding: 70px 40px;
        border-radius: 6px;
        margin-bottom: 30px;
    }
    .search-container {
        background-color: #1c1c1c;
        padding: 25px;
        border-radius: 8px;
        margin-bottom: 35px;
        border: 1px solid #282828;
    }
    </style>
""", unsafe_allow_html=True)

def fetch_live_movies(category_path):
    url = f"https://themoviedb.org{category_path}?api_key={API_KEY}"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            return data.get('results', [])[:6]
    except:
        return []

def display_movie_row(title, movies_list):
    st.markdown(f"<h3 style='color: white; margin-top: 30px; margin-bottom: 15px; font-size: 22px;'>{title}</h3>", unsafe_allow_html=True)
    if movies_list:
        cols = st.columns(6)
        for idx, movie in enumerate(movies_list):
            poster_path = movie.get('poster_path')
            poster_url = f"https://tmdb.org{poster_path}" if poster_path else "https://placeholder.com"
            release_year = movie.get('release_date', '0000')[:4]
            rating = round(movie.get('vote_average', 0.0), 1)
            with cols[idx]:
                st.markdown(f"""
                    <div class="movie-card">
                        <img src="{poster_url}">
                        <div class="movie-row-title">{movie.get('title')}</div>
                        <div class="movie-row-meta">
                            <span>{release_year}</span> | <span class="rating-star">★ {rating}</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)

# Hero Banner
st.markdown("""
    <div class="hero-banner">
        <h1 style="font-size: 55px; font-weight: bold; margin: 0; letter-spacing: 1px;">
            <span style="color: #E50914;">M</span>ovie <span style="color: #E50914;">T</span>ime
        </h1>
        <p style="font-size: 18px; color: #E5E5E5; max-width: 600px; margin-top: 10px; font-weight: 500;">
            Unlimited streaming insights. Explore automatically updated catalogs and real-time box office trending list.
        </p>
    </div>
""", unsafe_allow_html=True)

# Live Catalog Rows
display_movie_row("Trending Globally This Week", fetch_live_movies("trending/movie/week"))
display_movie_row("Action Blockbusters", fetch_live_movies("discover/movie?with_genres=28"))
display_movie_row("Sci-Fi & Fantasy Thrillers", fetch_live_movies("discover/movie?with_genres=878"))
display_movie_row("All-Time Top Rated Movies", fetch_live_movies("movie/top_rated"))
