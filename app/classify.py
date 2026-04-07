from regex_processor import classify_with_regex
from bert_processor import classify_with_bert
from llm_processor import classify_with_llm
import pandas as pd


def classify(logs):
    labels = []
    for source, log_message in logs:
        label = classify_log(source, log_message)
        labels.append(label)
    return labels


def classify_log(source, log_message):
    if source == "legacyCRM":
        label = classify_with_llm(log_message)
    else:
        label = classify_with_regex(log_message)
        if label is None:
            label = classify_with_bert(log_message)
    return label


def classify_csv(input_file):
    df = pd.read_csv(input_file)
    df["target_label"] = classify(list(zip(df["source"], df["log_message"])))
    output_file = "../resources/output.csv"
    df.to_csv(output_file, index=False)


if __name__ == "__main__":
    # logs = [
    #     ("ModernCRM", "2024-06-01 12:00:00 INFO User logged in"),
    #     ("ModernCRM", "2024-06-01 12:05:00 ERROR Database connection failed"),
    #     ("ModernCRM", "2024-06-01 12:10:00 WARNING Disk space low"),
    #     ("ModernCRM", "2024-06-01 12:15:00 INFO User logged out"),
    # ]
    # for log in logs:
    #     print(classify(log))
    classify_csv("../resources/test.csv")
