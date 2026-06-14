
import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="FSB Explorer",
    page_icon="⚙️",
    layout="centered"
)

questions = [
    {
        "text": "1. Koji izazov iz Challenge Boxa ti je bio najzanimljiviji?",
        "answers": {
            "A": ("Pogon grada", -1, 1),
            "B": ("Mehanizmi", -1, -1),
            "C": ("Robotika", 2, -2),
            "D": ("Konstrukcijski izazov", -2, 2),
        }
    },
    {
        "text": "2. Koji izazov bi najradije dodatno razvio?",
        "answers": {
            "A": ("Upravljanje energetskim sustavom", -1, 1),
            "B": ("Složeniji mehanički sklop", -2, -1),
            "C": ("Programiranje robota", 2, -2),
            "D": ("Veću i jaču konstrukciju", -2, 2),
        }
    },
    {
        "text": "3. Tijekom Challenge Boxa najviše si uživao u:",
        "answers": {
            "A": ("Planiranju i raspodjeli resursa", -1, 1),
            "B": ("Sastavljanju fizičkih mehanizama", -2, -1),
            "C": ("Upravljanju tehnologijom", 2, -2),
            "D": ("Testiranju nosivosti konstrukcije", -2, 2),
        }
    },
    {
        "text": "4. Da možeš dodati novu stanicu, odabrao bi:",
        "answers": {
            "A": ("Veliki energetski sustav", -1, 1),
            "B": ("Novi mehanički sklop", -2, -1),
            "C": ("Autonomnog robota", 2, -2),
            "D": ("Letjelicu ili napredno vozilo", 2, 2),
        }
    },
    {
        "text": "5. Što ti je zanimljivije?",
        "answers": {
            "A": ("Veliki infrastrukturni sustavi", -2, 2),
            "B": ("Strojevi i proizvodnja", -2, -1),
            "C": ("Automatizacija i umjetna inteligencija", 2, -2),
            "D": ("Vozila i mobilnost", 2, 2),
        }
    },
    {
        "text": "6. Kad vidiš neki proizvod, prvo razmišljaš:",
        "answers": {
            "A": ("Kako funkcionira kao veliki sustav", -2, 2),
            "B": ("Kako je konstruiran", -2, -1),
            "C": ("Kako bi se mogao automatizirati", 2, -2),
            "D": ("Kako postiže vrhunske performanse", 2, 2),
        }
    },
    {
        "text": "7. Što ti je zanimljivije stvarati?",
        "answers": {
            "A": ("Velike fizičke sustave i konstrukcije", -2, 2),
            "B": ("Novi proizvod koji će se proizvoditi", -2, -1),
            "C": ("Pametan autonomni sustav", 2, -2),
            "D": ("Napredna prijevozna sredstva", 2, 2),
        }
    },
    {
        "text": "8. Što ti je važnije kod projekta?",
        "answers": {
            "A": ("Pouzdanost velikih sustava", -2, 2),
            "B": ("Funkcionalnost i jednostavnost", -2, -1),
            "C": ("Inovacije i digitalne tehnologije", 2, -2),
            "D": ("Brzina i optimizacija", 2, 2),
        }
    },
    {
        "text": "9. Što te više motivira pri učenju?",
        "answers": {
            "A": ("Primjena znanja na velike sustave", -2, 2),
            "B": ("Rješavanje konkretnih inženjerskih problema", -2, -1),
            "C": ("Povezivanje mehanike, elektronike i programiranja", 2, -2),
            "D": ("Razvoj tehnologija za vozila i letjelice", 2, 2),
        }
    },
    {
        "text": "10. Nakon Challenge Boxa najviše bi želio saznati više o:",
        "answers": {
            "A": ("Energetici i velikim sustavima", -1, 1),
            "B": ("Konstruiranju i proizvodnji", -2, -1),
            "C": ("Robotici i automatizaciji", 2, -2),
            "D": ("Zrakoplovima i naprednim vozilima", 2, 2),
        }
    }
]

descriptions = {
    "BRODOGRADNJA": "Zanimaju te veliki sustavi, konstrukcije i složeni tehnički objekti. Ovaj studij povezuje klasično strojarstvo, projektiranje i velike inženjerske sustave.",
    "ZRAKOPLOVSTVO": "Privlače te napredne tehnologije, mobilnost, performanse i letjelice. Ovaj studij povezuje strojarstvo, aerodinamiku i razvoj zrakoplovnih sustava.",
    "STROJARSTVO": "Najviše ti odgovara široko klasično strojarstvo: konstruiranje, proizvodnja, mehanizmi, energetika i konkretni inženjerski problemi.",
    "MEHATRONIKA I ROBOTIKA": "Zanimaju te automatizacija, robotika, programiranje, senzori i pametni sustavi. Ovaj studij povezuje mehaniku, elektroniku i računarstvo."
}

def calculate_result(x_result, y_result):
    if x_result < 0 and y_result > 0:
        return "BRODOGRADNJA"
    elif x_result > 0 and y_result > 0:
        return "ZRAKOPLOVSTVO"
    elif x_result < 0 and y_result < 0:
        return "STROJARSTVO"
    else:
        return "MEHATRONIKA I ROBOTIKA"

def create_plot(x_result, y_result):
    fsb_blue = "#003B8E"
    fig, ax = plt.subplots(figsize=(10, 8))

    ax.axhline(0, color="black", linewidth=2)
    ax.axvline(0, color="black", linewidth=2)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-2.2, 2.2)

    ax.text(-1.25, 1.25, "BRODOGRADNJA", fontsize=16, fontweight="bold", ha="center", va="center", color=fsb_blue)
    ax.text(1.25, 1.25, "ZRAKOPLOVSTVO", fontsize=16, fontweight="bold", ha="center", va="center", color=fsb_blue)
    ax.text(-1.25, -1.25, "STROJARSTVO", fontsize=16, fontweight="bold", ha="center", va="center", color=fsb_blue)
    ax.text(1.25, -1.25, "MEHATRONIKA\nI ROBOTIKA", fontsize=15, fontweight="bold", ha="center", va="center", color=fsb_blue)

    ax.scatter(x_result, y_result, s=450, color="black", edgecolors="white", linewidth=2, zorder=5)
    ax.text(x_result + 0.1, y_result + 0.1, "Ti si ovdje", fontsize=13)

    ax.set_xlabel("Klasično strojarstvo  ←   INTERES   →  Napredne tehnologije", fontsize=12, labelpad=14)
    ax.set_ylabel("Vozila i mobilnost  ←   PODRUČJE   →  Veliki sustavi", fontsize=12, labelpad=14)
    ax.set_title("Koji smjer na FSB-u je za tebe?", fontsize=18, fontweight="bold", pad=18)
    ax.tick_params(axis="both", labelsize=10)
    ax.grid(True)
    ax.set_aspect("equal", adjustable="box")
    fig.subplots_adjust(left=0.18, right=0.98, top=0.88, bottom=0.18)
    return fig

st.title("FSB Explorer")
st.subheader("Koji smjer na FSB-u je za tebe?")

st.write(
    "Odgovori na 10 kratkih pitanja i otkrij koji ti FSB studij najviše odgovara "
    "prema načinu razmišljanja i izazovima koji su ti bili najzanimljiviji."
)

st.info(
    "Kviz je prototip za potrebe projekta o promjeni percepcije strojarstva. "
    "Rezultat nije službena preporuka za upis, nego alat za istraživanje interesa."
)

with st.form("fsb_quiz"):
    choices = []
    for i, question in enumerate(questions):
        st.markdown(f"### {question['text']}")
        option_labels = [f"{key}) {value[0]}" for key, value in question["answers"].items()]
        selected = st.radio("Odaberi odgovor:", option_labels, key=f"q_{i}", index=None)
        choices.append(selected)

    submitted = st.form_submit_button("Prikaži rezultat")

if submitted:
    if any(choice is None for choice in choices):
        st.warning("Odgovori na sva pitanja prije prikaza rezultata.")
    else:
        x_values = []
        y_values = []

        for question, selected in zip(questions, choices):
            selected_key = selected[0]
            _, x, y = question["answers"][selected_key]
            x_values.append(x)
            y_values.append(y)

        x_result = sum(x_values) / len(x_values)
        y_result = sum(y_values) / len(y_values)
        result = calculate_result(x_result, y_result)

        st.success(f"Tvoj rezultat: {result}")
        st.write(descriptions[result])

        st.write(f"**X rezultat:** {x_result:.2f}")
        st.write(f"**Y rezultat:** {y_result:.2f}")

        fig = create_plot(x_result, y_result)
        st.pyplot(fig)

        st.caption(
            "Napomena: graf je pojednostavljena interpretacija interesa i služi za poticanje daljnjeg istraživanja FSB studija."
        )
