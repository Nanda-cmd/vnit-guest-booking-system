def send_notification(user, message):
    # For hackathon: just print, could expand to sendmail or SMS
    print(f"[NOTIFY:{user.username}] {message}")
    # In-app popups from JS can be triggered via context flags