# Importation des bibliothèques nécessaires
import nltk
import streamlit as st
import string
import re    #regex permet de faire des opérations sur du texte

# Téléchargement des ressources NLTK (PAS de punkt)
nltk.download('averaged_perceptron_tagger')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download("punkt")
nltk.download("punkt_tab")


from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Chargement du texte de l'entreprise
with open('pub_entreprise.txt', 'r', encoding='utf-8') as f:
    data = f.read().replace('\n', ' ')

# --- Remplacement de sent_tokenize (sans NLTK) ---
def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text.strip())

sentences = split_sentences(data)

# Fonction de nettoyage et préparation du texte
def preprocess(sentence):
    words = word_tokenize(sentence, language='french')
    stop_words = stopwords.words('french')

    # Minuscule, suppression stopwords et ponctuation
    words = [
        word.lower()
        for word in words
        if word.lower() not in stop_words and word not in string.punctuation
    ]

    lemmatizer = WordNetLemmatizer()
    words = [lemmatizer.lemmatize(word) for word in words]
    return words

# Prétraitement de tout le corpus
corpus = [preprocess(sentence) for sentence in sentences]

# Fonction de recherche de la phrase la plus pertinente
def get_most_relevant_sentence(query):
    query = preprocess(query)
    max_similarity = 0
    most_relevant_sentence = ""

    for i, sentence in enumerate(corpus):
        similarity = len(set(query).intersection(sentence)) / float(len(set(query).union(sentence)))

        if similarity > max_similarity:
            max_similarity = similarity
            most_relevant_sentence = sentences[i]
    return most_relevant_sentence

# Interface utilisateur Streamlit
st.title("🤖 Chatbot de l'entreprise Khéweul")
st.subheader("Posez une question sur notre entreprise 👇")

question = st.text_input("Votre question ici :")

if question:
    response = get_most_relevant_sentence(question)

    if response:
        st.success("🤖 Réponse : " + response)
    else:
        st.warning("Désolé, je n'ai pas compris votre question. Pouvez-vous reformuler ?")
