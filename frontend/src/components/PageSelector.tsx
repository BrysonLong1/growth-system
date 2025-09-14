// frontend/src/components/PageSelector.tsx
import React from "react";

type Props = {
  pages: any[];
  selectedId?: number;
  onSelect: (id: number) => void;
};

export default function PageSelector({ pages, selectedId, onSelect }: Props) {
  return (
    <select value={selectedId} onChange={e => onSelect(Number(e.target.value))}>
      <option value="">Select source page</option>
      {pages.map(p => (
        <option key={p.id} value={p.id}>
          {p.handle} (fit {p.audience_fit?.toFixed(2)})
        </option>
      ))}
    </select>
  );
}
