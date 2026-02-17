THERAPY = {

    # ----------------------------
    # Anger
    # ----------------------------
    "anger": {
        "title": "Managing Anger",
        "validate": "It’s okay to feel angry. Your emotions are valid.",
        "explain": "Anger often comes from unmet expectations or feeling unheard.",
        "steps": [
            "Pause and take 5 slow breaths",
            "Step away from the trigger if possible",
            "Release energy through movement or writing"
        ],
        "prompt": "What specifically triggered this feeling?",
        "safety": None
    },

    # ----------------------------
    # Sadness
    # ----------------------------
    "sadness": {
        "title": "Understanding Sadness",
        "validate": "Feeling sad doesn’t mean you are weak.",
        "explain": "Sadness often follows loss, rejection, or emotional hurt.",
        "steps": [
            "Allow the feeling without judgment",
            "Talk to someone you trust",
            "Be gentle with yourself today"
        ],
        "prompt": "What’s been weighing on you recently?",
        "safety": None
    },

    # ----------------------------
    # Anxiety
    # ----------------------------
    "anxiety": {
        "title": "Coping With Anxiety",
        "validate": "You’re not alone in feeling this way.",
        "explain": "Anxiety often focuses on future uncertainty.",
        "steps": [
            "Slow your breathing",
            "Focus on what you can control",
            "Ground yourself in the present moment"
        ],
        "prompt": "What feels most uncertain right now?",
        "safety": None
    },

    # ----------------------------
    # Romantic Love
    # ----------------------------
    "romantic_love": {
        "title": "Understanding Romantic Love",
        "validate": "Falling in love can feel beautiful and overwhelming.",
        "explain": "Romantic love often brings excitement, vulnerability, and hope.",
        "steps": [
            "Reflect on what you truly value in this connection",
            "Communicate openly and honestly",
            "Maintain your own identity and balance"
        ],
        "prompt": "What do you appreciate most about this person?",
        "safety": None
    },

    # ----------------------------
    # Sexual Desire
    # ----------------------------
    "sexual_desire": {
        "title": "Exploring Sexual Desire",
        "validate": "Sexual feelings are a natural part of being human.",
        "explain": "Desire can be influenced by attraction, emotional closeness, or curiosity.",
        "steps": [
            "Reflect on whether your feelings align with your values",
            "Ensure any relationship is based on consent and mutual respect",
            "Communicate boundaries clearly"
        ],
        "prompt": "How do you feel about these desires?",
        "safety": None
    },

    # ----------------------------
    # Attraction
    # ----------------------------
    "attraction": {
        "title": "Understanding Attraction",
        "validate": "Feeling attracted to someone is completely natural.",
        "explain": "Attraction can be physical, emotional, intellectual, or all of them combined.",
        "steps": [
            "Notice what specifically draws you to them",
            "Reflect on whether the connection feels healthy",
            "Move at a pace that feels right for you"
        ],
        "prompt": "What qualities are you most drawn to?",
        "safety": None
    },

    # ----------------------------
    # Jealousy
    # ----------------------------
    "jealousy": {
        "title": "Working Through Jealousy",
        "validate": "Jealousy is a common human emotion.",
        "explain": "It often signals insecurity or fear of losing something important.",
        "steps": [
            "Identify what fear is underneath the jealousy",
            "Communicate honestly instead of reacting impulsively",
            "Build self-confidence and reassurance"
        ],
        "prompt": "What are you afraid might happen?",
        "safety": None
    },

    # ----------------------------
    # Insecurity
    # ----------------------------
    "insecurity": {
        "title": "Addressing Insecurity",
        "validate": "It’s human to doubt yourself sometimes.",
        "explain": "Insecurity often grows from comparison or fear of rejection.",
        "steps": [
            "Challenge negative self-talk",
            "Focus on your strengths",
            "Practice self-compassion"
        ],
        "prompt": "What thoughts are making you feel this way?",
        "safety": None
    },

    # ----------------------------
    # Loneliness
    # ----------------------------
    "loneliness": {
        "title": "Understanding Loneliness",
        "validate": "Feeling lonely doesn’t mean something is wrong with you.",
        "explain": "Loneliness can happen even when surrounded by people.",
        "steps": [
            "Reach out to someone you trust",
            "Engage in activities that connect you with others",
            "Be patient with yourself"
        ],
        "prompt": "When do you feel most alone?",
        "safety": None
    },

    # ----------------------------
    # Default Fallback
    # ----------------------------
    "default": {
        "title": "Emotional Support",
        "validate": "Thank you for sharing how you feel.",
        "explain": "Your emotions are important and deserve attention.",
        "steps": [
            "Take a moment to breathe deeply",
            "Reflect on what you're experiencing",
            "Be kind to yourself"
        ],
        "prompt": "Would you like to tell me more?",
        "safety": None
    }
}


def get_therapy_response(emotion):
    emotion = emotion.lower()

    if emotion in THERAPY:
        return THERAPY[emotion]

    return THERAPY["default"]
