import React, { useEffect, useState, useRef } from 'react';
import { Play, Pause, X, Brain, BookOpen, Volume2, Upload } from 'lucide-react';
import OrbitalGraph from './components/OrbitalGraph';
import QASidebar from './components/QASidebar';

export default function App() {
  const [graphData, setGraphData] = useState(null);
  const [selectedNode, setSelectedNode] = useState(null);
  const [isPaused, setIsPaused] = useState(false);
  const [startIdx, setStartIdx] = useState(1);
  const [syncMode, setSyncMode] = useState(false);
  const [audioUrl, setAudioUrl] = useState('/vishnu-sahasranamam.mp3');
  const audioRef = useRef(null);

  useEffect(() => {
    fetch(`/api/graph/overview?start=${startIdx}&limit=36`)
      .then((r) => r.json())
      .then((d) => {
        setGraphData(d);
        setSelectedNode((prev) => prev || d.core);
      })
      .catch(console.error);
  }, [startIdx]);

  const handleFocusNode = (nodeId) => {
    if (!graphData) return;
    if (nodeId === 'core') {
      setSelectedNode(graphData.core);
      return;
    }
    const found = graphData.nodes.find((n) => n.id === nodeId);
    if (found) setSelectedNode(found);
  };

  // Chant-Sync Mode: syncs audio playback time (or 2.5s/Nama cadence) with Knowledge Graph
  useEffect(() => {
    if (!syncMode || !graphData) return;
    const interval = setInterval(() => {
      const namas = graphData.nodes.filter((n) => n.type === 'Nama');
      if (namas.length === 0) return;
      const t = audioRef.current ? audioRef.current.currentTime : Date.now() / 1000;
      const idx = Math.floor(t / 0.72) % namas.length;
      setSelectedNode(namas[idx]);
    }, 500);
    return () => clearInterval(interval);
  }, [syncMode, graphData]);

  const handleAudioUpload = (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const url = URL.createObjectURL(file);
    setAudioUrl(url);
    setSyncMode(true);
  };

  return (
    <div className="app-layout">
      <main className="graph-stage">
        <div className="top-bar">
          <div className="brand-badge">
            <h1>Vishnu Sahasranamam — Orbital Knowledge Graph</h1>
            <p>4 Architectural Parts • 6 Questions • Anushtup Chandas • Mental Health &amp; Contextual Reasoning</p>
          </div>
          <div className="controls-bar">
            <button
              className="btn-pill"
              onClick={() => setStartIdx((s) => Math.max(1, s - 36))}
              disabled={startIdx <= 1}
            >
              ◀ Prev
            </button>
            <span className="btn-pill" style={{ cursor: 'default' }}>
              #{startIdx}–#{Math.min(startIdx + 35, 1000)} / 1000
            </span>
            <button
              className="btn-pill"
              onClick={() => setStartIdx((s) => (s + 36 <= 1000 ? s + 36 : s))}
              disabled={startIdx + 36 > 1000}
            >
              Next ▶
            </button>
            <button className="btn-pill" onClick={() => setIsPaused((p) => !p)}>
              {isPaused ? <Play size={14} /> : <Pause size={14} />}
              {isPaused ? 'Resume' : 'Pause'}
            </button>
            <button
              className="btn-pill"
              onClick={() => setSyncMode((s) => !s)}
              style={{
                borderColor: syncMode ? '#34d399' : undefined,
                color: syncMode ? '#34d399' : undefined,
              }}
            >
              <Volume2 size={14} />
              {syncMode ? 'Chant-Sync: ON' : 'Chant-Sync Mode'}
            </button>
            <label className="btn-pill" title="Load M.S. Subbulakshmi / Sahasranamam MP3">
              <Upload size={14} />
              Load Audio
              <input type="file" accept="audio/*" onChange={handleAudioUpload} style={{ display: 'none' }} />
            </label>
          </div>
        </div>
        {audioUrl && (
          <audio
            ref={audioRef}
            src={audioUrl}
            controls
            autoPlay
            style={{
              position: 'absolute',
              top: 72,
              right: 20,
              zIndex: 20,
              height: 36,
              borderRadius: 999,
            }}
          />
        )}

        <OrbitalGraph
          data={graphData}
          selectedNode={selectedNode}
          onSelectNode={setSelectedNode}
          isPaused={isPaused}
        />

        {selectedNode && (
          <div className="inspector-card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12 }}>
              <div>
                <span
                  style={{
                    fontSize: '0.68rem',
                    textTransform: 'uppercase',
                    letterSpacing: '0.08em',
                    color: '#38bdf8',
                    fontWeight: 600,
                  }}
                >
                  {selectedNode.type}
                  {selectedNode.is_repeated ? ` • Repeated (${selectedNode.occurrence})` : ''}
                </span>
                <h3 style={{ fontSize: '1.1rem', marginTop: 2 }}>
                  {selectedNode.sanskrit ? `${selectedNode.sanskrit} — ` : ''}
                  {selectedNode.label}
                </h3>
              </div>
              <button
                onClick={() => setSelectedNode(null)}
                style={{ background: 'none', border: 'none', color: '#94a3b8', cursor: 'pointer' }}
              >
                <X size={16} />
              </button>
            </div>

            {selectedNode.subtitle && (
              <p style={{ fontSize: '0.84rem', color: '#cbd5e1', marginTop: 8 }}>{selectedNode.subtitle}</p>
            )}
            {selectedNode.summary && (
              <p style={{ fontSize: '0.84rem', color: '#cbd5e1', marginTop: 8 }}>{selectedNode.summary}</p>
            )}
            {selectedNode.meaning && (
              <p style={{ fontSize: '0.86rem', color: '#fde68a', marginTop: 8 }}>
                <strong>Meaning:</strong> {selectedNode.meaning}
              </p>
            )}
            {selectedNode.relationship_entity && (
              <p style={{ fontSize: '0.82rem', color: '#38bdf8', marginTop: 8 }}>
                <strong>Relationship Entity:</strong> {selectedNode.relationship_entity}
              </p>
            )}
            {selectedNode.why_used && (
              <div style={{ marginTop: 10, fontSize: '0.82rem', color: '#e2e8f0', display: 'flex', gap: 8 }}>
                <BookOpen size={15} color="#a78bfa" style={{ flexShrink: 0, marginTop: 2 }} />
                <span><strong>Why Used:</strong> {selectedNode.why_used}</span>
              </div>
            )}
            {(selectedNode.mental_health_insight || selectedNode.psychological_context || selectedNode.modern_relevance) && (
              <div style={{ marginTop: 10, fontSize: '0.82rem', color: '#a7f3d0', display: 'flex', gap: 8 }}>
                <Brain size={15} color="#34d399" style={{ flexShrink: 0, marginTop: 2 }} />
                <span>
                  <strong>Mental Health &amp; Context:</strong>{' '}
                  {selectedNode.mental_health_insight || selectedNode.psychological_context || selectedNode.modern_relevance}
                </span>
              </div>
            )}
            {selectedNode.description && (
              <p style={{ fontSize: '0.84rem', color: '#cbd5e1', marginTop: 8 }}>{selectedNode.description}</p>
            )}
          </div>
        )}
      </main>

      <QASidebar onFocusNode={handleFocusNode} />
    </div>
  );
}
