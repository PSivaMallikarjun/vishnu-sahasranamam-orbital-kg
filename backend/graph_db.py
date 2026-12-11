import os
import networkx as nx
from data_seed import SECTIONS, QUESTIONS, THEMES, ALL_1000_NAMAS

try:
    import kuzu
    HAS_KUZU = True
except ImportError:
    HAS_KUZU = False

DB_PATH = os.path.join(os.path.dirname(__file__), "kuzu_db")


class GraphStore:
    def __init__(self):
        self.use_kuzu = HAS_KUZU
        self.G = nx.DiGraph()
        if self.use_kuzu:
            self.db = kuzu.Database(DB_PATH)
            self.conn = kuzu.Connection(self.db)
        self._init_and_seed()

    def _init_and_seed(self):
        for s in SECTIONS:
            self.G.add_node(s["id"], label=s["name"], type="Section", orbit=1,
                            order=s["order"], summary=s["summary"],
                            psychological_context=s["psychological_context"])
        for q in QUESTIONS:
            self.G.add_node(q["id"], label=f"Q{q['number']}: {q['transliteration']}", type="Question", orbit=1,
                            number=q["number"], sanskrit=q["sanskrit"], transliteration=q["transliteration"],
                            meaning=q["meaning"], modern_relevance=q["modern_relevance"])
        for t in THEMES:
            self.G.add_node(t["id"], label=t["name"], type="Theme", orbit=2,
                            color=t["color"], description=t["description"])

        for n in ALL_1000_NAMAS:
            nid = f"nama_{n['id']}"
            self.G.add_node(
                nid,
                nama_number=n["id"],
                label=f"#{n['id']} {n['transliteration']}",
                type="Nama",
                orbit=3,
                sanskrit=n["sanskrit"],
                transliteration=n["transliteration"],
                meaning=n["meaning"],
                shloka=n["shloka"],
                relationship_entity=n["relationship_entity"],
                why_used=n["why_used"],
                is_repeated=n["is_repeated"],
                occurrence=n["occurrence"],
                theme_id=n["theme"],
                question_id=n["question"],
            )
            self.G.add_edge(n["theme"], nid, type="BELONGS_TO_THEME")
            self.G.add_edge(n["question"], nid, type="ANSWERS_QUESTION")

        repeat_links = [
            (2, 258, "Shifts from Cosmic Omnipresence to Active Protection of Dharma"),
            (258, 657, "Shifts from External Protection to Innermost Consciousness (Antaryami)"),
            (659, 886, "Shifts from Boundless Space/Time to Eternal Remainder after Dissolution"),
        ]
        for src, dst, reason in repeat_links:
            self.G.add_edge(f"nama_{src}", f"nama_{dst}", type="REPEATS_WITH_CONTEXT", reason=reason)

    def get_overview(self, start: int = 1, limit: int = 36):
        end = start + limit - 1
        nodes = []
        included_ids = set()

        for nid, attrs in self.G.nodes(data=True):
            if attrs.get("type") != "Nama":
                nodes.append({"id": nid, **attrs})
                included_ids.add(nid)
            else:
                num = attrs.get("nama_number", 0)
                if start <= num <= end:
                    nodes.append({"id": nid, **attrs})
                    included_ids.add(nid)

        edges = [
            {"source": u, "target": v, **attrs}
            for u, v, attrs in self.G.edges(data=True)
            if u in included_ids and v in included_ids
        ]

        return {
            "core": {
                "id": "core",
                "label": "Vishnu Sahasranamam",
                "subtitle": f"1000 Names • Showing #{start}–#{min(end, 1000)} • Anushtup Chandas",
                "type": "Core",
                "orbit": 0,
            },
            "total_namas": 1000,
            "start": start,
            "limit": limit,
            "nodes": nodes,
            "edges": edges,
        }

    def search_namas(self, q: str):
        q_lower = q.lower()
        results = []
        for nid, attrs in self.G.nodes(data=True):
            if attrs.get("type") != "Nama":
                continue
            haystack = (
                f"{attrs.get('nama_number','')} {attrs.get('transliteration','')} "
                f"{attrs.get('meaning','')} {attrs.get('relationship_entity','')} "
                f"{attrs.get('why_used','')}"
            ).lower()
            if q_lower in haystack or q in attrs.get("sanskrit", ""):
                results.append({"id": nid, **attrs})
        return results[:15]
