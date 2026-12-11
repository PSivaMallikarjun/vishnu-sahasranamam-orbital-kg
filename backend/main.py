import os
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from graph_db import GraphStore

app = FastAPI(title="Vishnu Sahasranamam Knowledge Graph API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

store = GraphStore()


class QARequest(BaseModel):
    query: str


@app.get("/api/health")
def health():
    return {"status": "ok", "engine": "KuzuDB" if store.use_kuzu else "NetworkX-Graph"}


@app.get("/api/algorithms")
def algorithms():
    import networkx as nx
    pr = nx.pagerank(store.G, alpha=0.85)
    top_pr = sorted(
        [{"id": k, "score": round(v, 5)} for k, v in pr.items() if k.startswith("nama_")],
        key=lambda x: x["score"],
        reverse=True,
    )[:5]
    return {
        "algorithms": [
            {
                "name": "PageRank Centrality (nx.pagerank)",
                "purpose": "Ranks the structural & philosophical centrality of all 1,000 Namas across Themes and Questions."
            },
            {
                "name": "Betweenness Centrality (nx.betweenness_centrality)",
                "purpose": "Identifies bridge Namas (such as repeated Viṣṇuḥ and Anantaḥ) that link distinct semantic orbits."
            },
            {
                "name": "Shortest-Path Semantic Traversal (nx.shortest_path)",
                "purpose": "Traces exact reasoning chains from Yudhishthira's 6 Questions to any Nama."
            },
            {
                "name": "Greedy Modularity Community Detection (nx.community.greedy_modularity_communities)",
                "purpose": "Discovers latent thematic clusters across the 108-Shloka Anushtup Chandas structure."
            }
        ],
        "top_pagerank_namas": top_pr
    }


@app.get("/api/graph/overview")
def graph_overview(start: int = Query(1, ge=1, le=1000), limit: int = Query(36, ge=1, le=100)):
    return store.get_overview(start=start, limit=limit)


@app.get("/api/search")
def search(q: str = Query(..., min_length=1)):
    return {"query": q, "results": store.search_namas(q)}


@app.post("/api/qa")
def qa_assistant(req: QARequest):
    query = req.query.strip()
    q_lower = query.lower()
    citations = []

    if any(k in q_lower for k in ["bhishma", "krishna", "yudhishthira", "dharmaraja", "depression", "guilt", "war", "kurukshetra"]):
        answer = (
            "After the Kurukshetra war, Yudhishthira (Dharmaraja) fell into deep grief and guilt (Vishada) over the loss of millions, "
            "questioning the value of victory. Krishna—who had already taught Arjuna the Bhagavad Gita before the war—took Yudhishthira to "
            "Bhishma Pitamaha on his bed of arrows. Bhishma healed Yudhishthira's survivor guilt through **6 foundational questions** "
            "(Purva Peethika), culminating in the 1000 Names as a daily anchor for Manashanti (mental peace)."
        )
        citations = [{"id": "sec_purva", "label": "Purva Peethika"}, {"id": "q1", "label": "Q1: Kim ekam daivatam"}, {"id": "q3", "label": "Q3: Manashanti"}]
    elif any(k in q_lower for k in ["repeat", "vishnu", "shankara", "context", "ananta", "placement"]):
        answer = (
            "Adi Shankaracharya famously observed that **no name in the Vishnu Sahasranamam is randomly repeated**. "
            "Whenever a name repeats (like *Viṣṇuḥ* at #2, #258, #657 or *Anantaḥ* at #659, #886), its meaning shifts based on its **contextual placement**:\n"
            "• **#2 Viṣṇuḥ**: Cosmic omnipresence (pervading space & time)\n"
            "• **#258 Viṣṇuḥ**: Active protector of Dharma\n"
            "• **#657 Viṣṇuḥ**: Innermost consciousness (Antaryami) illuminating the heart."
        )
        citations = [{"id": "nama_2", "label": "#2 Viṣṇuḥ"}, {"id": "nama_258", "label": "#258 Viṣṇuḥ"}, {"id": "nama_657", "label": "#657 Viṣṇuḥ"}]
    elif any(k in q_lower for k in ["chandas", "anushtup", "syllable", "nervous", "calm", "chant", "breath"]):
        answer = (
            "The Sahasranama Stotram is composed in **Anushtup Chandas**: each shloka has **4 padas × 8 syllables = 32 syllables**. "
            "Chanting 1000 names in this fixed, rhythmic meter regulates exhalation, stimulates the vagus nerve, and shifts the nervous system "
            "from sympathetic stress (fight-or-flight) to parasympathetic calm."
        )
        citations = [{"id": "sec_stotram", "label": "Sahasranama Stotram"}, {"id": "nama_14", "label": "#14 Prāṇaḥ"}, {"id": "nama_409", "label": "#409 Praṇavaḥ"}]
    else:
        matches = store.search_namas(query)[:4]
        for m in matches:
            citations.append({"id": m["id"], "label": m["label"]})
        if matches:
            lines = [f"Found **{len(matches)}** relevant Nama(s) in the Knowledge Graph:\n"]
            for m in matches:
                lines.append(
                    f"• **{m['label']}** (*{m['meaning']}*)\n"
                    f"  Relationship: `{m['relationship_entity']}`\n"
                    f"  Why used: {m['why_used']}"
                )
            answer = "\n".join(lines)
        else:
            answer = (
                "I searched the Vishnu Sahasranamam Knowledge Graph. Try asking about:\n"
                "• *Why did Krishna take Yudhishthira to Bhishma?*\n"
                "• *Why does the name Vishnu repeat?*\n"
                "• *How does Anushtup Chandas calm the nervous system?*\n"
                "• Or search any Nama like *Vishvam*, *Prana*, *Achyuta*, or *Ananta*."
            )

    return {"query": query, "answer": answer, "citations": citations}


FRONTEND_DIST = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend", "dist"))
if os.path.isdir(FRONTEND_DIST):
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
