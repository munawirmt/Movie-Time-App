import streamlit as st

# വെബ് പേജിന്റെ ലേഔട്ട് വൈഡ് സ്ക്രീൻ ആക്കുന്നു
st.set_page_config(layout="wide", page_title="Movie Time")

# പ്രൊഫഷണൽ തിയേറ്റർ ലുക്കിലുള്ള CSS ഡിസൈൻ (100% ഫിക്സഡ്)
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
        padding: 15px;
        text-align: center;
        transition: transform 0.3s ease-in-out;
        box-shadow: 0 4px 8px rgba(0,0,0,0.5);
        border: 1px solid #282828;
    }
    .movie-row-card:hover {
        transform: scale(1.06);
        box-shadow: 0 10px 20px rgba(0,0,0,0.8);
        border-color: #E50914;
    }
    /* ഡിജിറ്റൽ തിയേറ്റർ പോസ്റ്റർ ബോക്സ് */
    .digital-poster {
        background: linear-gradient(135deg, #232526 0%, #414345 100%);
        height: 200px;
        border-radius: 4px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding: 10px;
        border-bottom: 3px solid #E50914;
        box-shadow: inset 0 0 20px rgba(0,0,0,0.6);
    }
    .poster-icon {
        font-size: 32px;
        margin-bottom: 10px;
    }
    .poster-text {
        font-size: 14px;
        font-weight: bold;
        color: #FFFFFF;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .movie-row-title {
        font-size: 14px !important;
        font-weight: bold !important;
        color: #FFFFFF !important;
        margin-top: 12px;
        text-overflow: ellipsis;
        white-space: nowrap;
        overflow: hidden;
    }
    .movie-row-meta {
        font-size: 12px;
        color: #AAAAAA;
        margin-top: 4px;
    }
    .rating-star {
        color: #FFAD1F;
        font-weight: bold;
    }
    /* Genre Badge Style */
    .genre-badge {
        display: inline-block;
        background-color: #2e2e2e;
        color: #E50914;
        font-size: 10px;
        font-weight: bold;
        padding: 2px 6px;
        border-radius: 4px;
        margin: 2px;
        text-transform: uppercase;
    }
    /* ഹീറോ ബാനർ സ്റ്റൈൽ */
    .hero-banner {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        padding: 60px 40px;
        border-radius: 6px;
        margin-bottom: 30px;
        border-left: 5px solid #E50914;
    }
    /* സെർച്ച് ബോക്സ് പാനൽ */
    .search-container {
        background-color: #1c1c1c;
        padding: 25px;
        border-radius: 8px;
        margin-bottom: 35px;
        border: 1px solid #282828;
    }
    </style>
""", unsafe_allow_html=True)

# ഇന്ത്യൻ സിനിമകൾ ഉൾപ്പെടെയുള്ള മാസ്റ്റർ ഡാറ്റാബേസ് (Genre Tagging സഹിതം)
all_movies = [
    # Indian Blockbusters & Hits
    {"title": "Kalki 2898 AD", "year": "2024", "rating": "7.6", "icon": "🤖", "tags": ["sci-fi", "action", "fantasy", "indian"]},
    {"title": "Manjummel Boys", "year": "2024", "rating": "8.4", "icon": "🧗", "tags": ["drama", "thriller", "survival", "malayalam"]},
    {"title": "Aavesham", "year": "2024", "rating": "7.9", "icon": "🕶️", "tags": ["action", "comedy", "gangster", "malayalam"]},
    {"title": "Jawan", "year": "2023", "rating": "7.0", "icon": "💥", "tags": ["action", "thriller", "masala", "indian"]},
    {"title": "Leo", "year": "2023", "rating": "7.2", "icon": "👑", "tags": ["action", "thriller", "crime", "tamil"]},
    {"title": "Drishyam 2", "year": "2021", "rating": "8.4", "icon": "👁️", "tags": ["thriller", "drama", "crime", "malayalam"]},
    
    # Hollywood Action / Sci-Fi
    {"title": "Deadpool & Wolverine", "year": "2024", "rating": "8.0", "icon": "🎬", "tags": ["action", "comedy", "superhero"]},
    {"title": "Gladiator II", "year": "2024", "rating": "7.5", "icon": "⚔️", "tags": ["action", "drama", "history"]},
    {"title": "Oppenheimer", "year": "2023", "rating": "8.5", "icon": "⚛️", "tags": ["drama", "history", "biography"]},
    {"title": "Dune: Part Two", "year": "2024", "rating": "8.6", "icon": "⏳", "tags": ["sci-fi", "adventure", "space"]},
    {"title": "John Wick: Chapter 4", "year": "2023", "rating": "7.7", "icon": "🔫", "tags": ["action", "thriller", "crime"]},
    {"title": "Interstellar", "year": "2014", "rating": "8.7", "icon": "🚀", "tags": ["sci-fi", "adventure", "space"]},
    {"title": "Inception", "year": "2010", "rating": "8.8", "icon": "🌀", "tags": ["sci-fi", "action", "thriller"]},
    {"title": "The Dark Knight", "year": "2008", "rating": "9.0", "icon": "🃏", "tags": ["action", "crime", "drama", "superhero"]},
    
    # All-Time Classics
    {"title": "The Shawshank Redemption", "year": "1994", "rating": "9.3", "icon": "🏦", "tags": ["drama", "classic"]},
    {"title": "The Godfather", "year": "1972", "rating": "9.2", "icon": "🎩", "tags": ["crime", "drama", "classic"]},
    {"title": "Pulp Fiction", "year": "1994", "rating": "8.9", "icon": "🍔", "tags": ["crime", "thriller", "classic"]},
    {"title": "Fight Club", "year": "1999", "rating": "8.8", "icon": "👊", "tags": ["drama", "thriller", "classic"]}
]
# ഹോം പേജ് ലേഔട്ട് റോകൾ
movie_database = {
    "Indian Blockbusters & Hits 🇮🇳": all_movies[0:6],
    "Sci-Fi & Action Masterpieces 🚀": all_movies[6:12],
    "All-Time Top Rated Movies 🏆": all_movies[12:18]
}

# റെക്കമൻഡേഷൻ ലോജിക് (Content-Based Core Algorithm)
def get_recommendations(selected_title):
    selected_movie = next(m for m in all_movies if m['title'] == selected_title)
    selected_tags = set(selected_movie['tags'])
    
    scored_movies = []
    for movie in all_movies:
        if movie['title'] != selected_title:
            current_tags = set(movie['tags'])
            match_score = len(selected_tags.intersection(current_tags))
            scored_movies.append((match_score, movie))
            
    scored_movies.sort(key=lambda x: x, reverse=True)
    return [movie for score, movie in scored_movies[:5]]

# Title Banner
st.markdown("""
    <div class="hero-banner">
        <h1 style="font-size: 55px; font-weight: bold; margin: 0; letter-spacing: 1px;">
            <span style="color: #E50914;">M</span>ovie <span style="color: #E50914;">T</span>ime
        </h1>
        <p style="font-size: 17px; color: #E5E5E5; max-width: 600px; margin-top: 10px; font-weight: 500;">
            Your professional stable cinema database. Fully operational with Indian Blockbusters and automated Genre Categorization.
        </p>
    </div>
""", unsafe_allow_html=True)

# AI Recommendation Section
st.markdown("<div class='search-container'>", unsafe_allow_html=True)
st.markdown("<h3 style='color: white; margin-top: 0; font-size: 20px;'>🔍 AI Recommendation Hub</h3>", unsafe_allow_html=True)

movie_titles = [m['title'] for m in all_movies]
selected_movie = st.selectbox("നിങ്ങൾക്ക് ഇഷ്ടപ്പെട്ട ഒരു സിനിമ സെലക്ട് ചെയ്യുക:", movie_titles)

if st.button("GENERATE RECOMMENDATIONS"):
    recommended_list = get_recommendations(selected_movie)
    
    st.markdown(f"<h4 style='color: #E50914; margin-top: 25px; margin-bottom: 15px;'>Because you liked '{selected_movie}', you may also like:</h4>", unsafe_allow_html=True)
    
    rec_cols = st.columns(5)
    for idx, movie in enumerate(recommended_list):
        genre_html = "".join([f'<span class="genre-badge">{t}</span>' for t in movie['tags'][:2]])
        
        with rec_cols[idx]:
            st.markdown(f"""
                <div class="movie-row-card">
                    <div class="digital-poster">
                        <div class="poster-icon">{movie['icon']}</div>
                        <div class="poster-text">{movie['title']}</div>
                    </div>
                    <div class="movie-row-title">{movie['title']}</div>
                    <div style="margin-top:5px; margin-bottom:5px;">{genre_html}</div>
                    <div class="movie-row-meta">
                        <span>{movie['year']}</span> | 
                        <span class="rating-star">★ {movie['rating']}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

# ഹോം പേജ് ഡിസ്പ്ലേ
for category, movies in movie_database.items():
    st.markdown(f"<h3 style='color: white; margin-top: 35px; margin-bottom: 15px; font-size: 22px; font-weight: bold;'>{category}</h3>", unsafe_allow_html=True)
    
    cols = st.columns(6)
    for idx, movie in enumerate(movies):
        genre_html = "".join([f'<span class="genre-badge">{t}</span>' for t in movie['tags'][:2]])
        with cols[idx]:
            st.markdown(f"""
                <div class="movie-row-card">
                    <div class="digital-poster">
                        <div class="poster-icon">{movie['icon']}</div>
                        <div class="poster-text">{movie['title']}</div>
                    </div>
                    <div class="movie-row-title">{movie['title']}</div>
                    <div style="margin-top:5px; margin-bottom:5px;">{genre_html}</div>
                    <div class="movie-row-meta">
                        <span>{movie['year']}</span> | 
                        <span class="rating-star">★ {movie['rating']}</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)
