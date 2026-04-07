import re


def classify_with_regex(log_message):
    system_notification: str = "System Notification"
    user_action: str = "User Action"
    regex_patterns = {
        r"User User\d+ logged (in|out).": user_action,
        r"Backup (started|ended) at .*": system_notification,
        r"Backup completed successfully.": system_notification,
        r"System updated to version .*": system_notification,
        r"File .* uploaded successfully by user .*": system_notification,
        r"Disk cleanup completed successfully.": system_notification,
        r"System reboot initiated by user .*": system_notification,
        r"Account with ID .* created by .*": user_action,
    }
    for pattern, label in regex_patterns.items():
        if re.search(pattern, log_message, re.IGNORECASE):
            return label
    return None


if __name__ == "__main__":
    print(classify_with_regex("test"))
