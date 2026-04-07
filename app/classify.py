from regex_processor import classify_with_regex


def classify(logs):
    labels = []
    for source, log_message in logs:
        label = classify_log(source, log_message)
        labels.append(label)
    return labels


def classify_log(source, log_message):
    if source == "legacyCRM":
        pass
    else:
        label = classify_with_regex(log_message)
        if label is None:
            pass
        return label


if __name__ == "__main__":
    logs = [
        ("ModernCRM", "2024-06-01 12:00:00 INFO User logged in"),
        ("ModernCRM", "2024-06-01 12:05:00 ERROR Database connection failed"),
        ("ModernCRM", "2024-06-01 12:10:00 WARNING Disk space low"),
        ("ModernCRM", "2024-06-01 12:15:00 INFO User logged out"),
    ]
    for log in logs:
        print(classify(log))
