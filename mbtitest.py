#QST A/B
questions = [
    ("Tu te sens plus énergisé(e) après avoir passé du temps seul(e) ?",
     "Oui, je me ressource seul(e)", "Non, j’ai besoin des autres", "I", "E"),

    ("Tu t’exprimes spontanément, ou tu préfères réfléchir avant de parler ?",
     "Oui, je m’exprime spontanément", "Non, je préfère réfléchir avant de parler", "E", "I"),

    ("Tu préfères un petit groupe d’amis proches plutôt qu’un grand cercle social ?",
     "Oui, petit cercle", "Non, grand cercle", "I", "E"),

    ("Tu imagines souvent des possibilités futures plutôt que te concentrer sur le présent ?",
     "Oui, je pense au futur", "Non, je reste dans le concret", "N", "S"),

    ("Tu remarques plus les détails concrets que les idées abstraites ?",
     "Oui, les détails concrets", "Non, les idées abstraites", "S", "N"),

    ("Tu préfères les concepts, théories, symboles plutôt que les faits pratiques ?",
     "Oui, les concepts", "Non, le pratique", "N", "S"),

    ("Tu prends tes décisions surtout avec la logique ?",
     "Oui, logique", "Non, émotions", "T", "F"),

    ("Tu évites les conflits même si tu as raison ?",
     "Oui, j’évite les conflits", "Non, je défends mon point", "F", "T"),

    ("Tu privilégies la vérité plutôt que les sentiments ?",
     "Oui, la vérité", "Non, les sentiments", "T", "F"),

    ("Tu aimes planifier tes journées ?",
     "Oui, j’aime planifier", "Non, je préfère improviser", "J", "P"),

    ("Tu procrastines souvent mais tu finis toujours par t’en sortir ?",
     "Oui, je procrastine", "Non, je fais les choses tôt", "P", "J"),

    ("Tu préfères quand tout est organisé plutôt que spontané ?",
     "Oui, organisé", "Non, spontané", "J", "P"),

    ("Tu décides vite, même avec peu d’informations ?",
     "Oui, je décide vite", "Non, je prends mon temps", "J", "P"),

    ("Tu changes souvent d’intérêt ou de passion ?",
     "Oui, très souvent", "Non, je reste constant(e)", "P", "J"),

    ("Tu analyses les gens sans t’en rendre compte ?",
     "Oui, tout le temps", "Non, pas vraiment", "N", "S"),

    ("Tu ressens les émotions des autres très facilement ?",
     "Oui, très facilement", "Non, pas vraiment", "F", "T"),

    ("Tu préfères comprendre le 'pourquoi' plutôt que le 'comment' ?",
     "Oui, le pourquoi", "Non, le comment", "N", "S"),

    ("Tu es du genre à foncer sans réfléchir ?",
     "Oui, j’agis vite", "Non, je réfléchis avant", "P", "J"),

    ("Tu réfléchis beaucoup avant d’agir ?",
     "Oui, beaucoup", "Non, pas vraiment", "I", "E"),

    ("Tu préfères improviser plutôt que suivre un plan ?",
     "Oui, improviser", "Non, suivre un plan", "P", "J"),
]

#MAPPING MBTI → PERSONNAGE D'ANIME
mbti_to_anime = {
    "INTJ": ("Light Yagami", "Stratégique, froid(e), visionnaire, toujours plusieurs coups d'avance."),
    "INTP": ("L", "Analytique, logique, pense différemment du reste du monde."),
    "ENTJ": ("Makima", "Autoritaire, charismatique, contrôle total."),
    "ENTP": ("Yumeko Jabami", "Brillant(e), joueur(se), imprévisible."),

    "INFJ": ("Tomié", "Mystérieux(se), intense, influence les autres sans effort."),
    "INFP": ("Shinji Ikari", "Sensible, introspectif(ve), en quête de sens."),
    "ENFJ": ("Tanjiro", "Empathique, protecteur(trice), guidé(e) par ses valeurs."),
    "ENFP": ("Momo", "Émotionnel(le), spontané(e), lumineux(se)."),

    "ISTJ": ("Levi Ackerman", "Discipliné(e), méthodique, fiable."),
    "ISFJ": ("Hinata Hyuga", "Douce, loyale, protectrice."),
    "ESTJ": ("Asuka Langley", "Direct(e), compétitif(ve), exigeant(e)."),
    "ESFJ": ("Ochaco Uraraka", "Chaleureux(se), sociable, motivé(e) par les autres."),

    "ISTP": ("Denji", "Instinctif(ve), impulsif(ve), aime l'action."),
    "ISFP": ("Ken Kaneki", "Sensible, artistique, lutte avec son identité."),
    "ESTP": ("Goku", "Énergique, impulsif(ve), adore les défis."),
    "ESFP": ("Power", "Chaotique, expressive, imprévisible."),
}

#MAPPING MBTI → CARACTÉRISTIQUES
mbti_caracteristiques = {
    "INTJ": "Stratégique, indépendant(e), visionnaire, aime comprendre les systèmes.",
    "INTP": "Analytique, logique, curieux(se), adore résoudre des problèmes.",
    "ENTJ": "Leader naturel, ambitieux(se), direct(e), orienté(e) résultats.",
    "ENTP": "Créatif(ve), joueur(se), adore débattre, pense vite et différemment.",

    "INFJ": "Mystérieux(se), idéaliste, profond(e), très intuitif(ve).",
    "INFP": "Sensible, rêveur(se), guidé(e) par ses valeurs, très empathique.",
    "ENFJ": "Chaleureux(se), protecteur(trice), inspirant(e), bon communicateur.",
    "ENFP": "Spontané(e), enthousiaste, imaginatif(ve), émotionnel(le).",

    "ISTJ": "Responsable, discipliné(e), fiable, aime l’ordre et la structure.",
    "ISFJ": "Gentil(le), loyal(e), protecteur(trice), attentionné(e).",
    "ESTJ": "Organisé(e), franc(he), efficace, aime diriger.",
    "ESFJ": "Sociable, chaleureux(se), aime aider, très relationnel(le).",

    "ISTP": "Pratique, calme, aime l’action, pense vite sous pression.",
    "ISFP": "Artistique, sensible, discret(ète), très émotionnel(le).",
    "ESTP": "Énergique, impulsif(ve), adore les défis, fonceur(se).",
    "ESFP": "Expressif(ve), fun, aime briller, très spontané(e)."
}

#Calcul MBTI
def calculer_mbti():
    scores = {"I":0, "E":0, "N":0, "S":0, "T":0, "F":0, "J":0, "P":0}

    for question, A_text, B_text, A_letter, B_letter in questions:
        print("\n" + question)
        print(f"A = {A_text}")
        print(f"B = {B_text}")

        rep = input("Choisis A ou B : ").upper()
        while rep not in ["A", "B"]:
            rep = input("Réponds seulement A ou B : ").upper()

        if rep == "A":
            scores[A_letter] += 1
        else:
            scores[B_letter] += 1

    mbti = ""
    mbti += "I" if scores["I"] >= scores["E"] else "E"
    mbti += "N" if scores["N"] >= scores["S"] else "S"
    mbti += "T" if scores["T"] >= scores["F"] else "F"
    mbti += "J" if scores["J"] >= scores["P"] else "P"

    return mbti

#Result
def personnage_pour_mbti(mbti):
    return mbti_to_anime.get(mbti, ("Inconnu", "Aucune description disponible."))

if __name__ == "__main__":
    print("=== Test MBTI Anime ===")
    mbti = calculer_mbti()

    perso, desc = personnage_pour_mbti(mbti)
    caract = mbti_caracteristiques.get(mbti, "Aucune information disponible.")

    print("\n=== Résultat ===")
    print("Ton MBTI :", mbti)
    print("Personnage associé :", perso)
    print("Description du personnage :", desc)
    print("Caractéristiques de ton MBTI :", caract)
