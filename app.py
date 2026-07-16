import streamlit as st
import pickle

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

# ---------------- LOAD DATA ----------------

movies = pickle.load(open("movies_list.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# ---------------- RECOMMEND FUNCTION ----------------

def recommend(movie_name):

    index = movies[movies["title"] == movie_name].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        key=lambda x: x[1],
        reverse=True
    )

    recommended_movies = []

    for i in distances[1:6]:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies


# ---------------- CSS ----------------

st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#141E30,#243B55);
}

/* Hide Streamlit Menu */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Title */

.title{
text-align:center;
font-size:52px;
font-weight:bold;
color:white;
margin-top:10px;
}

.subtitle{
text-align:center;
font-size:18px;
color:#d1d5db;
margin-bottom:30px;
}

/* Sidebar */

section[data-testid="stSidebar"]{
background:#111827;
}

section[data-testid="stSidebar"] *{
color:white;
}

/* Button */

.stButton>button{
width:100%;
height:55px;
background:#E50914;
color:white;
font-size:20px;
font-weight:bold;
border:none;
border-radius:12px;
}

.stButton>button:hover{
background:#ff3030;
}

/* Card */

.card{
background:white;
padding:18px;
margin-top:15px;
border-radius:15px;
box-shadow:0px 5px 15px rgba(0,0,0,.25);
border-left:6px solid #E50914;
}

.movie{
font-size:22px;
font-weight:bold;
color:#202020;
}

.footer{
text-align:center;
color:white;
margin-top:30px;
font-size:15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🎬 Movie Recommender")

    st.write("---")

    st.write("### Features")

    st.write("✔ Content Based Recommendation")
    st.write("✔ Cosine Similarity")
    st.write("✔ Machine Learning")
    st.write("✔ Top 5 Movies")

    st.write("---")

    st.success("Python + Scikit-Learn + Streamlit")


# ---------------- HEADER ----------------

st.markdown("""
<div class="title">
🎬 Movie Recommendation System
</div>

<div class="subtitle">
Discover movies similar to your favourite movie using Machine Learning
</div>
""", unsafe_allow_html=True)

# ---------------- SELECT MOVIE ----------------

selected_movie = st.selectbox(
    "Choose a Movie",
    movies["title"].values
)

# ---------------- BUTTON ----------------

if st.button("Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.markdown(
        "<h2 style='color:white;'>Recommended Movies</h2>",
        unsafe_allow_html=True
    )

    for i, movie in enumerate(recommendations, start=1):

        st.markdown(f"""
        <div class="card">

        <div class="movie">
        {i}. {movie}
        </div>

        </div>
        """, unsafe_allow_html=True)

# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">

Developed using <b>Python</b> • <b>Pandas</b> • <b>Scikit-Learn</b> • <b>Streamlit</b>

</div>
""", unsafe_allow_html=True)