import streamlit as st
from streamlit_authenticator import Authenticate
from streamlit_option_menu import option_menu
import pandas as pd

# Charger le csv des utilisateurs
df = pd.read_csv("csv_app_streamlit_part3.csv")

# Construire le dictionnaire attendu par streamlit_authenticator
lesDonneesDesComptes = {"usernames": {}}

for _, row in df.iterrows():
    lesDonneesDesComptes["usernames"][row["usernames"]] = {
        "name": row["name"],
        "password": row["password"],
        "email": row["email"],
        "failed_login_attemps": 0,  # Sera géré automatiquement
        "logged_in": False,         # Sera géré automatiquement
        "role": row["role"]
    }


authenticator = Authenticate(
    lesDonneesDesComptes,  # Les données des comptes
    "cookie name",         # Le nom du cookie, un str quelconque
    "cookie key",          # La clé du cookie, un str quelconque
    30,                    # Le nombre de jours avant que le cookie expire
)

authenticator.login()

images = {
      "chat1":"chat1.jpg",
      "chat2":"chat2.jpg",
      "chat3":"chat3.jpg",
      "avatar_lego":"avatar_lego.jpeg"
}


def accueil():
    st.title("Bienvenue sur la page de Aline !")

if st.session_state["authentication_status"]:
    accueil()

    # Création du menu dans la sidebar
    with st.sidebar:
        # Le bouton de déconnexion
        authenticator.logout("Déconnexion")
        
        username = st.session_state.get("name", "Invité")  # nom de l'utilisateur connecté
        selection = option_menu(
            menu_title=f"Bienvenue {username}👋",  
            options = ["🤩 Accueil", "😻 Les photos de mes chats"]
            )
     # On indique au programme quoi faire en fonction du choix
    if selection == "🤩 Accueil":
        st.write("Bienvenue sur ma page d'accueil !")
        st.image(images.get('avatar_lego'))
    elif selection == "😻 Les photos de mes chats":
        st.write("Bienvenue sur l'album photo de mes chats")
        # Création de 3 colonnes 
        col1, col2, col3 = st.columns(3)
        with col1:
            st.header("Voici Snow")
            st.image(images.get("chat1"))
        with col2:
            st.header("Voici Nala")
            st.image(images.get("chat2"))
        with col3:
            st.header("Voici Silver")
            st.image(images.get("chat3"))

elif st.session_state["authentication_status"] is False:
    st.error("L'username ou le password est/sont incorrect")
elif st.session_state["authentication_status"] is None:
    st.warning('Les champs username et mot de passe doivent être remplie')
