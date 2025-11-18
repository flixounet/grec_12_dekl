# grec_12_declinaison.py
# Révision 1re et 2e déclinaisons grecques (noms f. et m.)
# Avec petit clavier grec intégré (sans accents)

import random
import streamlit as st

st.set_page_config(page_title="Grec – 1re & 2e déclinaisons", page_icon="📚")

CASES = ["Nom.", "Voc.", "Acc.", "Gen.", "Dat."]
NUMBERS = ["Singulier", "Pluriel"]

# Les formes sont données SANS article et SANS accents
NOUNS = {
    "hemera": {
        "label_fr": "ἡμέρα – le jour (1re décl. fém. en -α)",
        "forms": {
            "Singulier": {
                "Nom.": "ημερα",
                "Voc.": "ημερα",
                "Acc.": "ημεραν",
                "Gen.": "ημερας",
                "Dat.": "ημεραι",   # ἡμερᾳ → simplifié
            },
            "Pluriel": {
                "Nom.": "ημεραι",
                "Voc.": "ημεραι",
                "Acc.": "ημερας",
                "Gen.": "ημερων",
                "Dat.": "ημεραις",
            },
        },
    },
    "glotta": {
        "label_fr": "γλῶττα – la langue (1re décl. fém. en -α bref)",
        "forms": {
            "Singulier": {
                "Nom.": "γλωττα",
                "Voc.": "γλωττα",
                "Acc.": "γλωτταν",
                "Gen.": "γλωττης",
                "Dat.": "γλωττηι",  # γλωττῃ
            },
            "Pluriel": {
                "Nom.": "γλωτται",
                "Voc.": "γλωτται",
                "Acc.": "γλωττας",
                "Gen.": "γλωττων",
                "Dat.": "γλωτταις",
            },
        },
    },
    "kephale": {
        "label_fr": "κεφαλη – la tête (1re décl. fém. en -η)",
        "forms": {
            "Singulier": {
                "Nom.": "κεφαλη",
                "Voc.": "κεφαλη",
                "Acc.": "κεφαλην",
                "Gen.": "κεφαλης",
                "Dat.": "κεφαληι",  # κεφαλῃ
            },
            "Pluriel": {
                "Nom.": "κεφαλαι",
                "Voc.": "κεφαλαι",
                "Acc.": "κεφαλας",
                "Gen.": "κεφαλων",
                "Dat.": "κεφαλαις",
            },
        },
    },
    "logos": {
        "label_fr": "λογος – le discours (2e décl. masc. en -ος)",
        "forms": {
            "Singulier": {
                "Nom.": "λογος",
                "Voc.": "λογε",
                "Acc.": "λογον",
                "Gen.": "λογου",
                "Dat.": "λογωι",  # λογῳ
            },
            "Pluriel": {
                "Nom.": "λογοι",
                "Voc.": "λογοι",
                "Acc.": "λογους",
                "Gen.": "λογων",
                "Dat.": "λογοις",
            },
        },
    },
}


def normalize_answer(s: str) -> str:
    """Comparaison indulgente : minuscules, sans espaces."""
    return s.strip().lower().replace(" ", "")


def new_question(mode: str, noun_choice: str | None = None):
    """Crée une nouvelle question aléatoire."""
    if mode == "Un nom précis" and noun_choice:
        noun_key = noun_choice
    else:
        noun_key = random.choice(list(NOUNS.keys()))
    number = random.choice(NUMBERS)
    case = random.choice(CASES)
    return {"noun_key": noun_key, "number": number, "case": case}


# ---------- Gestion de l'état global ----------

if "question" not in st.session_state:
    st.session_state.question = None

if "n_total" not in st.session_state:
    st.session_state.n_total = 0
    st.session_state.n_correct = 0
    st.session_state.feedback = ""
    st.session_state.last_result = None

# eigener Buffer für die Antwort (nicht als Widget-Key benutzt)
if "answer_buffer" not in st.session_state:
    st.session_state.answer_buffer = ""


# ---------- Petit clavier grec ----------

def greek_keyboard():
    """Met à jour st.session_state.answer_buffer (PAS de key de widget)."""
    letters_rows = [
        ["α", "β", "γ", "δ", "ε", "ζ", "η", "θ"],
        ["ι", "κ", "λ", "μ", "ν", "ξ", "ο", "π"],
        ["ρ", "σ", "τ", "υ", "φ", "χ", "ψ", "ω", "ς"],
    ]

    st.markdown("**Clavier grec :**")
    for row in letters_rows:
        cols = st.columns(len(row))
        for i, letter in enumerate(row):
            if cols[i].button(letter, key=f"k_{letter}_{i}"):
                st.session_state.answer_buffer += letter

    col_del, col_space = st.columns(2)
    if col_del.button("⌫", key="k_backspace"):
        st.session_state.answer_buffer = st.session_state.answer_buffer[:-1]
    if col_space.button("espace", key="k_space"):
        st.session_state.answer_buffer += " "


# ---------- Interface générale ----------

st.title("📚 Grec : 1ʳᵉ & 2ᵉ déclinaisons (avec clavier)")

st.write(
    """
Révision des noms :

- ἡμέρα (le jour)  
- γλῶττα (la langue)  
- κεφαλή (la tête)  
- λόγος (le discours)

👉 On écrit **sans article** et **sans accents/espirations**.
"""
)

mode = st.sidebar.radio(
    "Mode",
    ["Apprendre les tableaux", "S'entraîner (quiz)"]
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    f"Score : **{st.session_state.n_correct} / {st.session_state.n_total}**"
)

# ---------- Mode 1 : tableaux ----------

if mode == "Apprendre les tableaux":
    import pandas as pd

    noun_key = st.selectbox(
        "Choisis un nom à réviser :",
        options=list(NOUNS.keys()),
        format_func=lambda k: NOUNS[k]["label_fr"],
    )
    noun = NOUNS[noun_key]

    st.subheader(noun["label_fr"])
    st.write("Tableau (sans article, sans accents) :")

    data = {num: [] for num in NUMBERS}
    index = []

    for case in CASES:
        index.append(case)
        for num in NUMBERS:
            data[num].append(noun["forms"][num][case])

    df = pd.DataFrame(data, index=index)
    st.table(df)

    st.info("Astuce : cache une colonne et essaie de réciter les formes de mémoire.")

# ---------- Mode 2 : quiz ----------

if mode == "S'entraîner (quiz)":
    st.subheader("Quiz de déclinaison")

    quiz_mode = st.radio(
        "Type de quiz :",
        ["Mélange de tous les noms", "Un nom précis"],
        horizontal=True,
    )

    noun_choice = None
    if quiz_mode == "Un nom précis":
        noun_choice = st.selectbox(
            "Nom pour le quiz :",
            options=list(NOUNS.keys()),
            format_func=lambda k: NOUNS[k]["label_fr"],
        )

    # Neue Frage, falls nötig
    if st.session_state.question is None:
        st.session_state.question = new_question(
            "Un nom précis" if quiz_mode == "Un nom précis" else "Mélange de tous les noms",
            noun_choice=noun_choice,
        )

    q = st.session_state.question
    noun = NOUNS[q["noun_key"]]
    expected = noun["forms"][q["number"]][q["case"]]

    st.markdown(f"**Nom :** {noun['label_fr']}")
    st.markdown(f"**Forme demandée :** {q['case']} – **{q['number'].lower()}**")

    # 1. Bildschirm-Tastatur → schreibt in answer_buffer
    greek_keyboard()

    # 2. Textfeld, das den Buffer anzeigt; KEIN key gesetzt
    answer = st.text_input(
        "Ta réponse (clavier grec + clavier normal possibles) :",
        value=st.session_state.answer_buffer,
    )
    # Nutzer-Eingabe (Tippen) zurück in den Buffer schreiben
    st.session_state.answer_buffer = answer

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Valider"):
            if answer.strip() == "":
                st.warning("Écris d'abord une forme.")
            else:
                st.session_state.n_total += 1
                if normalize_answer(answer) == normalize_answer(expected):
                    st.session_state.n_correct += 1
                    st.session_state.last_result = True
                    st.session_state.feedback = (
                        f"✅ **Correct !** La forme était bien **{expected}**."
                    )
                else:
                    st.session_state.last_result = False
                    st.session_state.feedback = (
                        f"❌ Ce n'est pas ça.\n\nLa bonne forme est : **{expected}**."
                    )

    with col2:
        if st.button("Question suivante"):
            st.session_state.question = new_question(
                "Un nom précis" if quiz_mode == "Un nom précis" else "Mélange de tous les noms",
                noun_choice=noun_choice,
            )
            st.session_state.feedback = ""
            st.session_state.last_result = None
            st.session_state.answer_buffer = ""

    if st.session_state.feedback:
        st.markdown("---")
        st.markdown(st.session_state.feedback)

    st.markdown("---")
    st.write(f"Score : **{st.session_state.n_correct} / {st.session_state.n_total}**")
