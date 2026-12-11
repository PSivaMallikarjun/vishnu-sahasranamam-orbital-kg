import React, { useState, useRef, useEffect } from 'react';
import { Sparkles, Send, Compass } from 'lucide-react';

const QUICK_PROMPTS = [
  'Why did Krishna take Yudhishthira to Bhishma?',
  'Why does the name Vishnu repeat?',
  'How does Anushtup Chandas calm the nervous system?',
  'Tell me about Prana',
];

export default function QASidebar({ onFocusNode }) {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: 'Namaste! I am your **Vishnu Sahasranamam Knowledge Graph Assistant**.\n\nAsk me about Yudhishthira’s 6 questions, Adi Shankaracharya’s contextual reasoning for repeated names, Anushtup Chandas, or search any Nama.',
      citations: [
        { id: 'sec_purva', label: 'Purva Peethika' },
        { id: 'nama_2', label: '#2 Viṣṇuḥ' },
      ],
    },
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const sendQuery = async (text) => {
    const q = (text || input).trim();
    if (!q || loading) return;

    setMessages((prev) => [...prev, { role: 'user', text: q }]);
    if (!text) setInput('');
    setLoading(true);

    try {
      const res = await fetch('/api/qa', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: q }),
      });
      const data = await res.json();
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', text: data.answer, citations: data.citations || [] },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: 'assistant', text: 'Unable to reach the Knowledge Graph API. Please ensure the Python backend is running.' },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <Sparkles size={18} color="#fbbf24" />
          <h2 style={{ fontSize: '0.95rem', fontWeight: 600 }}>Sahasranamam Q&amp;A</h2>
        </div>
        <p style={{ fontSize: '0.75rem', color: '#94a3b8', marginTop: 4 }}>
          Graph-grounded reasoning &amp; mental health insights
        </p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6, marginTop: 10 }}>
          {QUICK_PROMPTS.map((p, i) => (
            <button
              key={i}
              onClick={() => sendQuery(p)}
              style={{
                background: 'rgba(255,255,255,0.05)',
                border: '1px solid rgba(255,255,255,0.1)',
                color: '#cbd5e1',
                fontSize: '0.7rem',
                padding: '4px 8px',
                borderRadius: 8,
                cursor: 'pointer',
              }}
            >
              {p}
            </button>
          ))}
        </div>
      </div>

      <div className="sidebar-messages">
        {messages.map((m, idx) => (
          <div key={idx} className={`msg ${m.role === 'user' ? 'msg-user' : 'msg-assistant'}`}>
            <div>{m.text}</div>
            {m.citations && m.citations.length > 0 && (
              <div style={{ marginTop: 6 }}>
                {m.citations.map((c, ci) => (
                  <button
                    key={ci}
                    className="citation-chip"
                    onClick={() => onFocusNode(c.id)}
                    title="Focus in Orbital Graph"
                  >
                    <Compass size={12} />
                    {c.label}
                  </button>
                ))}
              </div>
            )}
          </div>
        ))}
        {loading && (
          <div className="msg msg-assistant" style={{ color: '#94a3b8' }}>
            Querying Knowledge Graph…
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <form
        className="sidebar-input"
        onSubmit={(e) => {
          e.preventDefault();
          sendQuery();
        }}
      >
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask about a Nama, Bhishma, or Chandas…"
        />
        <button type="submit" disabled={loading}>
          <Send size={16} />
        </button>
      </form>
    </aside>
  );
}
