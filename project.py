import streamlit as st
from groq import Groq

# Initialize Groq client
client = Groq(api_key="you_key_here")

# Function to generate recipe
def generate_recipe(ingredients, cuisine, diet):
    prompt = f"""
    Generate a delicious recipe.

    Ingredients: {ingredients}
    Cuisine: {cuisine}
    Diet: {diet}

    Return the recipe in the following format:

    ## Recipe Name

    ### Ingredients
    - List of ingredients

    ### Instructions
    1. Step one
    2. Step two

    ### Cooking Time

    ### Servings

    ### Tips
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content


# ---------------- Streamlit UI ---------------- #

st.set_page_config(
    page_title="Flavor Forge — AI Recipe Generator",
    page_icon="🍳",
    layout="centered"
)

# ---------- Custom color palette: "Spiced Plum" ----------
# Deep aubergine background, warm saffron + coral accents, cream text
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600&display=swap');

:root {
    --bg-deep:      #1F1526;
    --bg-panel:     #2A1E33;
    --bg-panel-2:   #34243F;
    --saffron:      #F4B942;
    --coral:        #EF6F6C;
    --sage:         #8FBFA6;
    --cream:        #F6EFE4;
    --muted:        #B9A8C4;
}

.stApp {
    background: radial-gradient(circle at 20% 0%, #2C1D38 0%, #1F1526 55%, #17101E 100%);
    color: var(--cream);
    font-family: 'Inter', sans-serif;
}

/* Hide default streamlit chrome for a cleaner look */
#MainMenu, footer, header {visibility: hidden;}

/* ---------- Hero header ---------- */
.hero-wrap {
    text-align: center;
    padding: 2.2rem 1rem 1.6rem 1rem;
    margin-bottom: 1.2rem;
    border-radius: 20px;
    background: linear-gradient(135deg, rgba(244,185,66,0.10), rgba(239,111,108,0.10));
    border: 1px solid rgba(244,185,66,0.18);
}

.hero-title {
    font-family: 'Fraunces', serif;
    font-size: 2.6rem;
    font-weight: 700;
    background: linear-gradient(90deg, var(--saffron), var(--coral));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
    letter-spacing: -0.5px;
}

.hero-sub {
    color: var(--muted);
    font-size: 1.02rem;
    font-weight: 500;
}

/* ---------- Section labels ---------- */
.section-label {
    font-family: 'Fraunces', serif;
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--saffron);
    margin: 1.4rem 0 0.4rem 0;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ---------- Inputs ---------- */
.stTextArea textarea {
    background-color: var(--bg-panel) !important;
    color: var(--cream) !important;
    border: 1.5px solid rgba(244,185,66,0.25) !important;
    border-radius: 14px !important;
    font-size: 0.98rem !important;
}
.stTextArea textarea:focus {
    border-color: var(--coral) !important;
    box-shadow: 0 0 0 3px rgba(239,111,108,0.18) !important;
}
.stTextArea textarea::placeholder {
    color: var(--muted) !important;
    opacity: 0.7;
}

div[data-baseweb="select"] > div {
    background-color: var(--bg-panel) !important;
    border: 1.5px solid rgba(244,185,66,0.25) !important;
    border-radius: 14px !important;
    color: var(--cream) !important;
}
div[data-baseweb="select"] span {
    color: var(--cream) !important;
}
div[data-baseweb="popover"] {
    background-color: var(--bg-panel-2) !important;
}

label, .stSelectbox label, .stTextArea label {
    color: var(--muted) !important;
    font-weight: 500 !important;
    font-size: 0.85rem !important;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* ---------- Button ---------- */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, var(--saffron), var(--coral));
    color: #1F1526;
    font-weight: 700;
    font-size: 1.05rem;
    border: none;
    border-radius: 14px;
    padding: 0.75rem 1.5rem;
    margin-top: 1.6rem;
    box-shadow: 0 6px 20px rgba(239,111,108,0.30);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 26px rgba(239,111,108,0.42);
    color: #1F1526;
}
.stButton > button:active {
    transform: translateY(0px);
}

/* ---------- Alerts ---------- */
div[data-testid="stNotification"] {
    border-radius: 14px !important;
}

/* ---------- Recipe card ---------- */
.recipe-card {
    background: var(--bg-panel);
    border: 1px solid rgba(143,191,166,0.25);
    border-radius: 20px;
    padding: 1.8rem 2rem;
    margin-top: 1.4rem;
    box-shadow: 0 8px 30px rgba(0,0,0,0.35);
}
.recipe-card h2 {
    font-family: 'Fraunces', serif;
    color: var(--saffron) !important;
    border-bottom: 2px solid rgba(244,185,66,0.25);
    padding-bottom: 0.5rem;
}
.recipe-card h3 {
    color: var(--coral) !important;
    font-family: 'Fraunces', serif;
    margin-top: 1.2rem !important;
}
.recipe-card p, .recipe-card li {
    color: var(--cream) !important;
    line-height: 1.65;
}
.recipe-card strong {
    color: var(--sage) !important;
}

/* ---------- Divider ---------- */
hr {
    border-color: rgba(244,185,66,0.15) !important;
}

</style>
""", unsafe_allow_html=True)

# ---------- Hero ----------
st.markdown("""
<div class="hero-wrap">
    <div class="hero-title">🍳 Flavor Forge</div>
    <div class="hero-sub">Turn whatever's in your kitchen into something worth plating</div>
</div>
""", unsafe_allow_html=True)

# ---------- Inputs ----------
st.markdown('<div class="section-label">🥕 What have you got?</div>', unsafe_allow_html=True)
ingredients = st.text_area(
    "Ingredients",
    placeholder="Rice, Onion, Tomato, Dal",
    label_visibility="collapsed",
    height=100
)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-label">🌍 Cuisine</div>', unsafe_allow_html=True)
    cuisine = st.selectbox(
        "Cuisine",
        [
            "Indian",
            "Italian",
            "Chinese",
            "Mexican",
            "American",
            "Japanese"
        ],
        label_visibility="collapsed"
    )

with col2:
    st.markdown('<div class="section-label">🥗 Diet</div>', unsafe_allow_html=True)
    diet = st.selectbox(
        "Diet",
        [
            "Vegetarian",
            "Vegan",
            "Non-Vegetarian",
            "Keto",
            "Gluten-Free"
        ],
        label_visibility="collapsed"
    )

generate = st.button("Generate Recipe 🍽️")

if generate:
    if ingredients.strip() == "":
        st.warning("Please enter some ingredients.")
    else:
        with st.spinner("Cooking something delicious... 👨‍🍳"):
            recipe = generate_recipe(ingredients, cuisine, diet)

        st.success("Recipe Generated!")
        st.markdown('<div class="recipe-card">', unsafe_allow_html=True)
        st.markdown(recipe)
        st.markdown('</div>', unsafe_allow_html=True)