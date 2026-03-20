import spacy

nlp = spacy.load("xx_ent_wiki_sm")

def pos_tag(text):
    doc = nlp(text)
    return [(token.text, token.pos_) for token in doc]