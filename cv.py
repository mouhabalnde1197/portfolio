import streamlit as st
#configuration de la page
st.set_page_config("cv Hamadou balde,page_icon,layout=centreded")

#titre
st.title("technicien en géomatique")
st.markdown("---")
st.write("futur technicien supérieur en géomatique au CENTRE D'ENTREPRENARIAT ET DE DEVELOPPEMENT TECHNIQUE"," passionné par les systeme d'informaions geographiques(SIG)",",àla télédétection et à l'aménagement du territoire")
st.divider()
#formation 
st.header("formation")
st.write("Master en Espagnol")
st.write("à universite cheikh Anta Diop")
st.write("licence espagnol")
st.write("à universite cheikh Anta Diop")
st. write("Brevet Technique superieur")
st.write("au centre d'entreprenariat et de developpement technique")
st.write("baccalauréat")
st.write("lycée Alpha Molo Balde de Kolda")
with st.sidebar:
    st.header("Informations personnelles")
    st.write("Hamadou Balde")
    st.write("Email:hamadoub529@gmail.com")
    st.write("Adresse:KOLDA,SENEGAL")
    st.divider()
    #compétences
    st.header("compétences")
    st.markdown("""
    -suite burautique
    -cartographie
    -topographie
    -Analyse spatial
    -dessin architectural
    -collecte de donnees
    -Numérisation""")
