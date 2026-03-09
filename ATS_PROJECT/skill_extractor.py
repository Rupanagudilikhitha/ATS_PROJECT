import spacy

nlp = spacy.load("en_core_web_sm")
skills_database = [
"python","java","c","c++","sql","mysql",
"html","css","javascript","react","nodejs",
"machine learning","deep learning","data science",
"data analysis","pandas","numpy","matplotlib",
"aws","docker","kubernetes",
"testing","selenium","manual testing","automation testing",
"git","github","flask","django",
"communication","teamwork","problem solving"
]


def extract_skills(text):

    text = text.lower()
    extracted_skills = []

    for skill in skills_database:
        if skill in text:
            extracted_skills.append(skill)

    return extracted_skills