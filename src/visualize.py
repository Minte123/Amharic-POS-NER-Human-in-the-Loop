import matplotlib.pyplot as plt
import pandas as pd

def plot_entities(df):
    counts = {}

    for entities in df["ner_corrected"]:
        for ent in entities:
            label = ent["corrected_label"]
            counts[label] = counts.get(label, 0) + 1

    entity_df = pd.DataFrame(counts.items(), columns=["Entity", "Count"])
    entity_df.plot(kind="bar", x="Entity", y="Count", legend=False)
    plt.title("Named Entity Distribution (After Human Review)")
    plt.show()