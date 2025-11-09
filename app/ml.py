def predict_peak(date_str, purpose):
    # Very simple logic for hackathon: if in May or December, auto peak period
    if "05-" in date_str or "12-" in date_str or "conference" in purpose.lower():
        return True
    return False