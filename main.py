import tweepy
from textblob import TextBlob
import random
import time

# Synthetic trending topics and their initial sentiment scores (replace with real-time data)
trending_topics = {
    "AI Revolution": 0.8,  # Positive
    "Climate Change Concerns": -0.7, # Negative
    "Economic Uncertainty": -0.3,  # Slightly Negative
    "Space Exploration Advances": 0.9, # Very Positive
    "Social Media Addiction": -0.5   # Negative
}

# Poem templates (adjust for better poetic quality)
poem_templates = {
    "positive": [
        "The sun shines bright, a world of {adjective}.",
        "Hope blossoms like a {noun}, a joyful sight.",
        "Dreams take flight on wings of {noun}, soaring high."
    ],
    "negative": [
        "Shadows fall, a world of {adjective}.",
        "Despair lingers like a {noun}, a mournful cry.",
        "Tears descend on petals of {noun}, a somber sigh."
    ],
    "neutral": [
        "The world unfolds, a tapestry of {adjective}.",
        "Life flows like a {noun}, a constant stream.",
        "Thoughts drift on currents of {noun}, a silent dream."
    ]
}

# Word lists (expand for richer vocabulary)
positive_adjectives = ["radiant", "vibrant", "joyful", "hopeful"]
negative_adjectives = ["gloomy", "bleak", "sorrowful", "desolate"]
neutral_adjectives = ["calm", "serene", "quiet", "peaceful"]

positive_nouns = ["rose", "song", "star", "dawn"]
negative_nouns = ["thorn", "storm", "shadow", "night"]
neutral_nouns = ["river", "stone", "wind", "tree"]

def get_sentiment_category(sentiment_score):
    if sentiment_score > 0.3:
        return "positive"
    elif sentiment_score < -0.3:
        return "negative"
    else:
        return "neutral"

def generate_poem(topic, sentiment_score):
    category = get_sentiment_category(sentiment_score)
    template = random.choice(poem_templates[category])

    if category == "positive":
        adjective = random.choice(positive_adjectives)
        noun = random.choice(positive_nouns)
    elif category == "negative":
        adjective = random.choice(negative_adjectives)
        noun = random.choice(negative_nouns)
    else:
        adjective = random.choice(neutral_adjectives)
        noun = random.choice(neutral_nouns)

    poem_line = template.format(adjective=adjective, noun=noun)
    return f"{topic}: {poem_line}"

# Main loop (simulating real-time updates and poem generation)
for topic, sentiment in trending_topics.items():
    poem = generate_poem(topic, sentiment)
    print(poem)
    time.sleep(1) # Simulate delay between updates