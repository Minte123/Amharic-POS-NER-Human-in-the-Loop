from src.scrape_bbc_amharic import scrape_articles
from src.preprocess import clean_text
from src.pos_tagger import pos_tag
from src.ner_model import ner_tag
from src.human_in_loop import apply_human_feedback
from src.visualize import plot_entities

def main():
    df = scrape_articles(limit=5)

    df["clean_text"] = df["text"].apply(clean_text)
    df["pos_tags"] = df["clean_text"].apply(pos_tag)
    df["ner_tags"] = df["clean_text"].apply(ner_tag)
    df["ner_corrected"] = df["ner_tags"].apply(apply_human_feedback)

    plot_entities(df)

    df.to_csv("data/processed/annotated_data.csv", index=False)

if __name__ == "__main__":
    main()