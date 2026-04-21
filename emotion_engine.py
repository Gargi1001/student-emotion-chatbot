from transformers import pipeline

# Load the emotion classifier once to save memory
# This model detects: joy, sadness, anger, fear, surprise, love
classifier = pipeline("text-classification", 
                      model="bhadresh-savani/distilbert-base-uncased-emotion")

def get_emotion(user_text):
    result = classifier(user_text)
    label = result[0]['label']
    score = result[0]['score']
    return label, score