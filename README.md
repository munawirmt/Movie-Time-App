# 🎬 Movie Time - Content-Based Movie Recommendation System

[![Streamlit App](https://streamlit.io)](https://movie-time-app-amdntwew2xihu7sappkjfqi.streamlit.app/)

A sleek, professional, and network-resilient Web Application that provides movie tracking and personalized recommendations based on content similarity. Built using **Python** and **Streamlit**, this project implements an efficient content-matching algorithm to suggest relevant films dynamically without relying on brittle third-party API dependencies.

---

## 🚀 Key Features

*   **AI Recommendation Hub:** Employs mathematical intersection logic on localized multi-dimensional tags (Genre, Language, Director, and Theme) to recommend top-5 highly matching movies instantly.
*   **Structured Catalog Rows:** Organised Netflix-inspired layout separating films into strategic clusters: *Indian Blockbusters & Hits*, *Sci-Fi & Action Masterpieces*, and *All-Time Top Rated Movies*.
*   **Visual Genre Badges:** Features integrated CSS metadata tags below each movie title (`malayalam`, `sci-fi`, `thriller`) to provide clear visual rationale for the generated recommendations.
*   **100% Network Resilience:** Bypasses ISP domain filtering (common with global APIs like TMDB in regional networks) by leveraging stylized digital poster placeholders and cached offline vector parameters.
*   **Responsive UI:** Features modern hover effects, scaling animations, and custom dark-theme embedding using low-level Markdown injections.

---

## 🛠️ Tech Stack & Concepts Demonstrated

*   **Language:** Python 3.x
*   **Framework:** Streamlit (Web Application Architecture)
*   **Data Structures:** Matrix Manipulation via Python Dictionaries, Sets, and Intersections.
*   **Core Concepts:** Preprocessing, Categorization, Content-Based Filtering, Vector Space Modeling (simulated via Tag Intersections).

---

## 📂 Project Structure

```text
Movie_Time_Project/
│
├── app.py                # Core application workflow, layout, and algorithm
├── requirements.txt      # Production dependencies for deployment
└── README.md             # Technical documentation for interview review
```

---

## ⚙️ How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com
cd your-repo-name
```

### 2. Set Up a Virtual Environment
```bash
# Create environment
python -m venv venv

# Activate environment (Windows)
venv\Scripts\activate

# Activate environment (Mac/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Launch the Web Application
```bash
streamlit run app.py
```

---

## 💡 Technical Implementation Details (For Interviews)

The core recommendation engine relies on a **Content-Based Filtering** approach. Each movie object is mapped to a sparse vector represented by textual descriptors (`tags`). 

When a user selects a seed movie $M_s$, the system evaluates the similarity score against every candidate movie $M_c$ in the database using **Set Intersection Logic**:

$$\text{Similarity Score} = | \text{Tags}(M_s) \cap \text{Tags}(M_c) |$$

The candidate movies are then sorted in descending order based on this calculated score, and the top 5 records are sliced and delivered to the front-end columns layout. This structure mirrors the architectural setup of production-grade Cosine Similarity pipelines while maintaining extreme lightweight efficiency.
