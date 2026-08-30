import streamlit as st
import requests

# വെബ് പേജിന്റെ ലേഔട്ട് വൈഡ് സ്ക്രീൻ ആക്കുന്നു
st.set_page_config(layout="wide", page_title="Movie Time")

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
    /* മൂവി കാർഡ് സ്റ്റൈൽ */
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
    /* ബാനർ സ്റ്റൈൽ */
    .hero-banner {
        background: linear-gradient(rgba(0,0,0,0.4), rgba(20,20,20,1)), url('https://unsplash.com');
        background-size: cover;
        background-position: center;
        padding: 70px 40px;
        border-radius: 6px;
        margin-bottom: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# ലൈവ് സെർവറിൽ നിന്നും സിനിമകൾ കൃത്യമായി എടുക്കാനുള്ള ഫങ്ഷൻ (Requests ഉപയോഗിച്ചത്)
def fetch_live_movies(category_path):
    url = f"https://themoviedb.org{category_path}?api_key={API_KEY}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json().get('results', [])[:6] # ആദ്യത്തെ 6 സിനിമകൾ
    except:
        pass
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
            movie_title = movie.get('title', 'Unknown Title')
            
            with cols[idx]:
                st.markdown(f"""
                    <div class="movie-row-card">
                        <img src="{poster_url}">
                        <div class="movie-row-title">{movie_title}</div>
                        <div class="movie-row-meta">
                            <span>{release_year}</span> | 
                            <span class="rating-star">★ {rating}</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
    else:
        st.error(f"Error loading {title}")

# 1. Movie Time Hero Banner (M and T highlighted)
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

# 2. വിവിധ കാറ്റഗറി വരികൾ (Rows) ഡിസ്പ്ലേ ചെയ്യുന്നു
display_movie_row("Trending Globally This Week", fetch_live_movies("trending/movie/week"))
display_movie_row("Action Blockbusters", fetch_live_movies("discover/movie?with_genres=28"))
display_movie_row("Sci-Fi & Fantasy Thrillers", fetch_live_movies("discover/movie?with_genres=878"))
display_movie_row("All-Time Top Rated Movies", fetch_live_movies("movie/top_rated"))
