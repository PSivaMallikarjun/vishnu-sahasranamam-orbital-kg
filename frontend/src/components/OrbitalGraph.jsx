import React, { useEffect, useRef, useState } from 'react';

const ORBIT_RADII = {
  1: 125,
  2: 225,
  3: 330,
};

const ORBIT_SPEEDS = {
  1: 0.00018,
  2: -0.00012,
  3: 0.00008,
};

export default function OrbitalGraph({ data, selectedNode, onSelectNode, isPaused }) {
  const [angleOffset, setAngleOffset] = useState(0);
  const [hoveredId, setHoveredId] = useState(null);
  const reqRef = useRef(null);
  const lastTimeRef = useRef(performance.now());

  useEffect(() => {
    const animate = (now) => {
      const dt = now - lastTimeRef.current;
      lastTimeRef.current = now;
      if (!isPaused) {
        setAngleOffset((prev) => prev + dt);
      }
      reqRef.current = requestAnimationFrame(animate);
    };
    reqRef.current = requestAnimationFrame(animate);
    return () => cancelAnimationFrame(reqRef.current);
  }, [isPaused]);

  if (!data) return null;

  const cx = 450;
  const cy = 400;

  // Group nodes by orbit
  const byOrbit = { 1: [], 2: [], 3: [] };
  data.nodes.forEach((n) => {
    if (byOrbit[n.orbit]) byOrbit[n.orbit].push(n);
  });

  // Compute positions
  const positions = { core: { x: cx, y: cy } };
  Object.entries(byOrbit).forEach(([orbitStr, list]) => {
    const orbit = Number(orbitStr);
    const r = ORBIT_RADII[orbit];
    const speed = ORBIT_SPEEDS[orbit];
    list.forEach((node, idx) => {
      const baseAngle = (idx / list.length) * Math.PI * 2;
      const theta = baseAngle + angleOffset * speed;
      positions[node.id] = {
        x: cx + r * Math.cos(theta),
        y: cy + r * Math.sin(theta),
      };
    });
  });

  const getNodeColor = (node) => {
    if (node.type === 'Section') return '#fbbf24';
    if (node.type === 'Question') return '#38bdf8';
    if (node.type === 'Theme') return node.color || '#a78bfa';
    if (node.type === 'Nama') return node.is_repeated ? '#f472b6' : '#34d399';
    return '#ffffff';
  };

  const getNodeRadius = (node) => {
    if (node.type === 'Section') return 14;
    if (node.type === 'Question') return 11;
    if (node.type === 'Theme') return 16;
    if (node.type === 'Nama') return node.is_repeated ? 12 : 9;
    return 10;
  };

  return (
    <svg
      viewBox="0 0 900 800"
      style={{ width: '100%', height: '100%', userSelect: 'none' }}
    >
      <defs>
        <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stopColor="#fde68a" stopOpacity="1" />
          <stop offset="45%" stopColor="#f59e0b" stopOpacity="0.85" />
          <stop offset="100%" stopColor="#f59e0b" stopOpacity="0" />
        </radialGradient>
        <filter id="glow">
          <feGaussianBlur stdDeviation="3.5" result="coloredBlur" />
          <feMerge>
            <feMergeNode in="coloredBlur" />
            <feMergeNode in="SourceGraphic" />
          </feMerge>
        </filter>
      </defs>

      {/* Orbital Rings */}
      {[1, 2, 3].map((orbit) => (
        <circle
          key={orbit}
          cx={cx}
          cy={cy}
          r={ORBIT_RADII[orbit]}
          fill="none"
          stroke="rgba(148, 163, 184, 0.14)"
          strokeDasharray={orbit === 2 ? '5 5' : 'none'}
          strokeWidth={1.2}
        />
      ))}

      {/* Edges */}
      {data.edges.map((edge, i) => {
        const src = positions[edge.source];
        const dst = positions[edge.target];
        if (!src || !dst) return null;

        const isHighlighted =
          selectedNode &&
          (selectedNode.id === edge.source || selectedNode.id === edge.target);
        const isRepeat = edge.type === 'REPEATS_WITH_CONTEXT';

        return (
          <line
            key={i}
            x1={src.x}
            y1={src.y}
            x2={dst.x}
            y2={dst.y}
            stroke={
              isRepeat
                ? 'rgba(244, 114, 182, 0.55)'
                : isHighlighted
                ? 'rgba(56, 189, 248, 0.75)'
                : 'rgba(148, 163, 184, 0.12)'
            }
            strokeWidth={isHighlighted || isRepeat ? 1.8 : 0.8}
            strokeDasharray={isRepeat ? '4 3' : 'none'}
          />
        );
      })}

      {/* Central Core Planet */}
      <g
        onClick={() => onSelectNode(data.core)}
        style={{ cursor: 'pointer' }}
      >
        <circle cx={cx} cy={cy} r={54} fill="url(#coreGlow)" />
        <circle
          cx={cx}
          cy={cy}
          r={32}
          fill="#fbbf24"
          stroke="#fef3c7"
          strokeWidth={2}
          filter="url(#glow)"
        />
        <text
          x={cx}
          y={cy + 4}
          textAnchor="middle"
          fill="#050816"
          fontSize="11"
          fontWeight="700"
        >
          1000 Names
        </text>
      </g>

      {/* Orbiting Nodes */}
      {data.nodes.map((node) => {
        const pos = positions[node.id];
        if (!pos) return null;
        const color = getNodeColor(node);
        const r = getNodeRadius(node);
        const isSelected = selectedNode?.id === node.id;
        const isHovered = hoveredId === node.id;

        return (
          <g
            key={node.id}
            transform={`translate(${pos.x}, ${pos.y})`}
            onClick={() => onSelectNode(node)}
            onMouseEnter={() => setHoveredId(node.id)}
            onMouseLeave={() => setHoveredId(null)}
            style={{ cursor: 'pointer' }}
          >
            {isSelected && (
              <circle
                r={r + 7}
                fill="none"
                stroke="#38bdf8"
                strokeWidth={2}
                strokeDasharray="3 3"
              />
            )}
            <circle
              r={isHovered ? r + 2.5 : r}
              fill={color}
              stroke="#050816"
              strokeWidth={1.5}
              filter={isSelected || isHovered ? 'url(#glow)' : undefined}
            />
            <text
              y={r + 13}
              textAnchor="middle"
              fill={isSelected || isHovered ? '#ffffff' : '#cbd5e1'}
              fontSize={node.type === 'Theme' ? '10.5' : '9.5'}
              fontWeight={isSelected || isHovered ? '600' : '400'}
            >
              {node.label.length > 22 ? node.label.slice(0, 20) + '…' : node.label}
            </text>
          </g>
        );
      })}
    </svg>
  );
}
