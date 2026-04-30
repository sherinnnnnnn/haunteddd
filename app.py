import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Haunted Mansion",
    page_icon="👻",
    layout="centered"
)

# ---------------- STYLE ----------------
st.markdown("""
<style>
.stApp {
    background-color: black;
    color: white;
}
h1, h2, h3, p, div {
    color: white;
}
.stButton>button {
    width: 100%;
    background-color: darkred;
    color: white;
    border-radius: 10px;
    height: 3em;
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION ----------------
if "scene" not in st.session_state:
    st.session_state.scene = "start"

# ---------------- FUNCTIONS ----------------
def go(next_scene):
    st.session_state.scene = next_scene
    st.rerun()

# ---------------- TITLE ----------------
st.title("👻 The Haunted Mansion: Extended Edition")

scene = st.session_state.scene

# ---------------- STORY ----------------

if scene == "start":
    st.write("You wake up in a dark room. The air is cold.")
    st.button("Continue", on_click=go, args=("room_choice",))

elif scene == "room_choice":
    st.write("A door creaks open. Do you:")
    st.button("Walk through the door", on_click=go, args=("hallway",))
    st.button("Stay in the room", on_click=go, args=("consumed",))

elif scene == "consumed":
    st.error("The walls begin to close in.")
    st.error("GAME OVER: The room consumes you.")

# ---------- HALLWAY ----------

elif scene == "hallway":
    st.write("You step into a long hallway. The walls drip with something red...")
    st.write("At the end of the hallway, you see:")
    st.button("A staircase leading down", on_click=go, args=("stairs",))
    st.button("A flickering light in another room", on_click=go, args=("light_room",))
    st.button("A cracked window", on_click=go, args=("window",))

# ---------- STAIRS ----------

elif scene == "stairs":
    st.write("You descend the stairs. Each step creaks loudly.")
    st.write("A shadow rushes past you.")
    st.write("You reach the basement filled with old coffins.")
    st.write("One coffin lid slowly opens...")
    st.button("Run back upstairs", on_click=go, args=("library",))
    st.button("Open another coffin", on_click=go, args=("coffin_death",))
    st.button("Hide behind crates", on_click=go, args=("forest_escape",))

elif scene == "library":
    st.write("You sprint upstairs.")
    st.write("The hallway is different now... endless doors line the walls.")
    st.write("You open one door and find a library.")
    st.write("'Knowledge is freedom,' whispers a voice.")
    st.button("Read a book", on_click=go, args=("book_escape",))
    st.button("Search for hidden passage", on_click=go, args=("secret_escape",))

elif scene == "book_escape":
    st.success("The book says: 'The exit lies beneath the moon.'")
    st.success("Moonlight shines in through a window.")
    st.success("ENDING: ESCAPE BY KNOWLEDGE")

elif scene == "secret_escape":
    st.success("You pull a hidden lever.")
    st.success("A secret tunnel opens outside.")
    st.success("ENDING: SECRET ESCAPE")

elif scene == "coffin_death":
    st.error("A pale hand grabs you!")
    st.error("GAME OVER: The creature drags you inside.")

elif scene == "forest_escape":
    st.write("You hide behind crates.")
    st.write("A ghastly figure emerges but passes by.")
    st.write("You find a hidden tunnel.")
    st.success("ENDING: FOREST ESCAPE")

# ---------- LIGHT ROOM ----------

elif scene == "light_room":
    st.write("You enter the room with the flickering light.")
    st.write("A candle burns beside a diary.")
    st.write("Last entry: 'The house feeds on fear.'")
    st.write("The candle goes out.")
    st.write("Cold breath touches your neck.")
    st.button("Run blindly into the dark", on_click=go, args=("blind_escape",))
    st.button("Stand still and wait", on_click=go, args=("darkness_death",))
    st.button("Whisper 'I am not afraid'", on_click=go, args=("courage_escape",))

elif scene == "blind_escape":
    st.success("You crash through a door and escape.")
    st.success("ENDING: ESCAPE")

elif scene == "darkness_death":
    st.error("The breath grows colder...")
    st.error("GAME OVER: You vanish into darkness.")

elif scene == "courage_escape":
    st.success("The breath stops.")
    st.success("A hidden door opens.")
    st.success("ENDING: COURAGE ESCAPE")

# ---------- WINDOW ----------

elif scene == "window":
    st.write("You approach the cracked window.")
    st.write("The glass shatters. Cold wind rushes in.")
    st.button("Climb out the window", on_click=go, args=("pain_escape",))
    st.button("Retreat back to hallway", on_click=go, args=("trapped_forever",))
    st.button("Call out for help", on_click=go, args=("guided_escape",))

elif scene == "pain_escape":
    st.success("You cut yourself climbing out.")
    st.success("You fall into the garden below.")
    st.success("ENDING: ESCAPE THROUGH PAIN")

elif scene == "trapped_forever":
    st.error("The hallway shifts and closes.")
    st.error("GAME OVER: Trapped forever.")

elif scene == "guided_escape":
    st.success("A voice says: Follow the light.")
    st.success("A lantern leads you safely to the village.")
    st.success("ENDING: GUIDED ESCAPE")

# ---------- RESTART ----------

st.write("")
st.write("---")
if st.button("🔄 Restart Game"):
    st.session_state.scene = "start"
    st.rerun()

