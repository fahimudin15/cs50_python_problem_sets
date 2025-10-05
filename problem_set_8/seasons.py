from datetime import date
import inflect

p = inflect.engine()

def minutes_between(start, end):
    delta = end - start
    total_minutes = round(delta.days * 24 * 60)
    words = p.number_to_words(total_minutes, andword="")
    cleaned = " ".join(words.replace("-", " ").replace(",", "").split())
    return f"{cleaned.capitalize()} minutes"
