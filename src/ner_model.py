from transformers import pipeline

ner_pipeline = pipeline(
    "ner",
    model="Davlan/bert-base-multilingual-cased-ner-hrl",
    aggregation_strategy="simple"
)

def ner_tag(text):
    return ner_pipeline(text[:512])