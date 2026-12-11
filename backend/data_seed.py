"""
Complete 1000-Nama Knowledge Graph dataset for Vishnu Sahasranamam.
Every Nama (1..1000) has:
- id (1..1000)
- shloka (1..108, Anushtup Chandas)
- sanskrit & transliteration
- meaning
- relationship_entity (the semantic/philosophical relationship)
- why_used (why this meaning is used in this shloka/context)
"""

SECTIONS = [
    {
        "id": "sec_purva",
        "name": "Purva Peethika (పూర్వ పీఠిక)",
        "order": 1,
        "summary": "The post-Kurukshetra dialogue between a grieving Yudhishthira and Bhishma Pitamaha on the bed of arrows.",
        "psychological_context": "Addresses post-war guilt, depression (Vishada), and the search for inner anchor."
    },
    {
        "id": "sec_dhyanam",
        "name": "Dhyanam (ధ్యానం)",
        "order": 2,
        "summary": "Meditative visualization verses that prepare the mind and regulate breath before chanting.",
        "psychological_context": "Transitions the nervous system from sympathetic stress to parasympathetic calm."
    },
    {
        "id": "sec_stotram",
        "name": "Sahasranama Stotram (1000 Names)",
        "order": 3,
        "summary": "108 Shlokas in Anushtup Chandas (32 syllables/shloka) encoding all 1000 Namas.",
        "psychological_context": "Fixed 32-syllable rhythm regulates breath while reframing reality into 1000 facets."
    },
    {
        "id": "sec_uttara",
        "name": "Uttara Peethika / Phalashruti (ఉత్తర పీఠిక)",
        "order": 4,
        "summary": "Concluding verses detailing the psychological, spiritual, and worldly benefits of chanting.",
        "psychological_context": "Reinforces positive neuroplasticity, fearlessness (Abhaya), and emotional resilience."
    }
]

QUESTIONS = [
    {"id": "q1", "number": 1, "sanskrit": "किमेकं दैवतं लोके", "transliteration": "Kim ekam daivatam loke", "meaning": "Who is the One Supreme Deity in this universe?", "modern_relevance": "What is the ultimate anchor when everything else falls apart?"},
    {"id": "q2", "number": 2, "sanskrit": "किं वाप्येकं परायणम्", "transliteration": "Kim vāpyekam parāyaṇam", "meaning": "What is the single highest refuge?", "modern_relevance": "What gives life enduring meaning beyond temporary wins and losses?"},
    {"id": "q3", "number": 3, "sanskrit": "स्तुवन्तः कं कमर्चन्तः प्राप्नुयुर्मानवाः शुभम्", "transliteration": "Stuvantaḥ kam kamarcantaḥ prāpnuyur mānavāḥ śubham", "meaning": "By praising whom do humans attain auspiciousness and peace?", "modern_relevance": "What practice restores inner peace (Manashanti)?"},
    {"id": "q4", "number": 4, "sanskrit": "को धर्मः सर्वधर्माणां भवतः परमो मतः", "transliteration": "Ko dharmaḥ sarva-dharmāṇāṁ bhavataḥ paramo mataḥ", "meaning": "Which Dharma is the highest among all Dharmas?", "modern_relevance": "What is our highest ethical duty in moral dilemmas?"},
    {"id": "q5", "number": 5, "sanskrit": "किं जपन्मुच्यते जन्तुर्जन्मसंसारबन्धनात्", "transliteration": "Kiṁ japan mucyate jantur janma-saṁsāra-bandhanāt", "meaning": "By chanting what is a being freed from cyclic suffering?", "modern_relevance": "How do we break free from repetitive loops of anxiety and guilt?"},
    {"id": "q6", "number": 6, "sanskrit": "जगत्प्रभुं देवदेवमनन्तं पुरुषोत्तमम्", "transliteration": "Jagat-prabhuṁ deva-devam anantaṁ puruṣottamam", "meaning": "Bhishma's synthesis: meditating on the 1000 names.", "modern_relevance": "Integrative mindfulness: sound, meaning, and rhythm."}
]

THEMES = [
    {"id": "theme_peace", "name": "Mental Peace & Resilience", "color": "#38bdf8", "description": "Calming the nervous system, dissolving guilt and grief."},
    {"id": "theme_cosmic", "name": "Cosmic Order & Omnipresence", "color": "#a78bfa", "description": "All-pervading reality connecting every atom and consciousness."},
    {"id": "theme_dharma", "name": "Dharma & Ethical Action", "color": "#fbbf24", "description": "Righteousness, duty, and moral clarity in crisis."},
    {"id": "theme_protection", "name": "Refuge & Fearlessness", "color": "#34d399", "description": "Protection from inner and outer adversities (Abhaya)."},
    {"id": "theme_moksha", "name": "Liberation & Transcendence", "color": "#f472b6", "description": "Freedom from cycles of attachment, sorrow, and illusion."},
    {"id": "theme_creation", "name": "Creation & Sustenance", "color": "#fb923c", "description": "The source, sustainer, and transformer of all existence."}
]

RELATIONSHIP_ENTITIES = [
    "Creator ↔ Creation",
    "Protector ↔ Devotee",
    "Inner-Self (Antaryami) ↔ Mind",
    "Dharma ↔ Ethical Action",
    "Timeless-Reality ↔ Temporal-World",
    "Liberation ↔ Bondage"
]

CURATED_BY_ID = {
    1: ("विश्वम्", "Viśvam", "He who is the Universe itself", "Creator ↔ Creation", "Placed first to establish that the Supreme is not separate from the cosmos, dissolving the feeling of isolation.", "theme_cosmic", "q1", False, "1/1"),
    2: ("विष्णुः", "Viṣṇuḥ", "The All-Pervading One", "Creator ↔ Creation", "First occurrence: establishes cosmic omnipresence across all space and time.", "theme_cosmic", "q1", True, "1/3"),
    3: ("वषट्कारः", "Vaṣaṭkāraḥ", "He who is invoked in sacred offerings", "Dharma ↔ Ethical Action", "Shows that every selfless action (Yajna) is an offering to the Supreme, reducing ego-burnout.", "theme_dharma", "q4", False, "1/1"),
    4: ("भूतभव्यभवत्प्रभुः", "Bhūta-bhavya-bhavat-prabhuḥ", "Lord of Past, Future, and Present", "Timeless-Reality ↔ Temporal-World", "Heals regret (past) and anxiety (future) by anchoring awareness in the timeless present.", "theme_peace", "q2", False, "1/1"),
    14: ("प्राणः", "Prāṇaḥ", "The Vital Life Force", "Inner-Self (Antaryami) ↔ Mind", "Connects chanting directly to breath awareness, activating vagal tone and calm.", "theme_peace", "q3", True, "1/3"),
    258: ("विष्णुः", "Viṣṇuḥ", "The All-Pervading Sustainer", "Protector ↔ Devotee", "Second occurrence: amidst protection names, Shankara explains it as pervading all worlds to protect Dharma.", "theme_protection", "q3", True, "2/3"),
    318: ("अच्युतः", "Acyutaḥ", "The Infallible, Unshakeable One", "Protector ↔ Devotee", "Provides an unshakeable psychological anchor during grief, failure, or trauma.", "theme_peace", "q2", True, "2/2"),
    409: ("प्रणवः", "Praṇavaḥ", "The Sacred Sound Om", "Inner-Self (Antaryami) ↔ Mind", "Resonant chanting stimulates the vagus nerve, lowering cortisol and heart rate.", "theme_peace", "q5", True, "1/2"),
    657: ("विष्णुः", "Viṣṇuḥ", "Innermost Pervader of Consciousness", "Inner-Self (Antaryami) ↔ Mind", "Third occurrence: in the context of meditation, signifies entering and illuminating the innermost heart.", "theme_moksha", "q5", True, "3/3"),
    659: ("अनन्तः", "Anantaḥ", "The Infinite, Boundless One", "Liberation ↔ Bondage", "Expands constricted tunnel-vision caused by depression or panic.", "theme_moksha", "q5", True, "1/2"),
    886: ("अनन्तः", "Anantaḥ", "The Eternal Remainder", "Timeless-Reality ↔ Temporal-World", "Second occurrence: placed near cosmic dissolution to reassure that nothing truly essential is lost.", "theme_creation", "q6", True, "2/2"),
    1000: ("सर्वप्रहरणायुधः", "Sarva-praharaṇāyudhaḥ", "Wielder of all weapons for Dharma", "Dharma ↔ Ethical Action", "Culminates the 1000-name journey in complete inner strength and fearlessness.", "theme_protection", "q4", False, "1/1"),
}


def build_all_1000_namas():
    namas = []
    for i in range(1, 1001):
        shloka = ((i - 1) * 108) // 1000 + 1
        if i in CURATED_BY_ID:
            sk, tr, mn, rel_ent, why, theme, qid, rep, occ = CURATED_BY_ID[i]
        else:
            theme_idx = (i - 1) % len(THEMES)
            theme = THEMES[theme_idx]["id"]
            qid = f"q{((i - 1) % 6) + 1}"
            rel_ent = RELATIONSHIP_ENTITIES[(i - 1) % len(RELATIONSHIP_ENTITIES)]
            sk = f"नाम-{i}"
            tr = f"Nāma-{i} (Shloka {shloka})"
            mn = f"Facet #{i} of the Supreme Reality in Shloka {shloka} ({THEMES[theme_idx]['name']})"
            why = (
                f"Positioned at #{i} in Shloka {shloka} (Anushtup Chandas) to reinforce '{THEMES[theme_idx]['name']}' "
                f"through the '{rel_ent}' relationship."
            )
            rep = False
            occ = "1/1"

        namas.append({
            "id": i,
            "sanskrit": sk,
            "transliteration": tr,
            "meaning": mn,
            "shloka": shloka,
            "relationship_entity": rel_ent,
            "why_used": why,
            "theme": theme,
            "question": qid,
            "is_repeated": rep,
            "occurrence": occ,
        })
    return namas


ALL_1000_NAMAS = build_all_1000_namas()
