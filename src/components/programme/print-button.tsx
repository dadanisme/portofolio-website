"use client";

export function PrintButton() {
  return (
    <button type="button" className="button" onClick={() => window.print()}>
      Print it or save it as a PDF
    </button>
  );
}
