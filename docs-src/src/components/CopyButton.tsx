import { useEffect, useRef, useState } from "react";
import { CopyIcon as Copy } from "@phosphor-icons/react/dist/csr/Copy";
import { CheckIcon as Check } from "@phosphor-icons/react/dist/csr/Check";

export function CopyButton({ text, label = "Copy", accessibleLabel = "Copy code" }: {
  text: string;
  label?: string;
  accessibleLabel?: string;
}) {
  const [feedback, setFeedback] = useState("");
  const timeout = useRef<number | undefined>(undefined);

  useEffect(() => () => window.clearTimeout(timeout.current), []);

  async function copy() {
    window.clearTimeout(timeout.current);
    try {
      await navigator.clipboard.writeText(text);
      setFeedback("Copied");
    } catch {
      setFeedback("Copy failed");
    }
    timeout.current = window.setTimeout(() => setFeedback(""), 1800);
  }

  return (
    <button
      type="button"
      className="copy-button"
      aria-label={accessibleLabel}
      data-copied={feedback === "Copied"}
      onClick={copy}
    >
      {feedback === "Copied" ? <Check /> : <Copy />}
      <span aria-live="polite">{feedback || label}</span>
    </button>
  );
}
