import { useState } from "react";
import { Check, Copy, Terminal } from "lucide-react";

interface CodeBlockProps {
  code: string;
  language?: string;
  filename?: string;
}

export function CodeBlock({ code, language = "python", filename }: CodeBlockProps) {
  const [copied, setCopied] = useState(false);

  const handleCopy = async () => {
    await navigator.clipboard.writeText(code.trim());
    setCopied(true);
    setTimeout(() => setCopied(false), 1800);
  };

  return (
    <div
      dir="ltr"
      className="my-5 overflow-hidden rounded-lg border border-white/[0.08] bg-[#1a1a1d]"
    >
      <div className="flex items-center justify-between border-b border-white/[0.06] px-4 py-2">
        <div className="flex items-center gap-2 text-xs text-zinc-400 font-mono">
          <Terminal className="h-3.5 w-3.5 text-sky-400" />
          <span>{filename ?? language}</span>
        </div>
        <button
          onClick={handleCopy}
          aria-label="Copy code"
          className="inline-flex items-center gap-1.5 rounded px-2 py-1 text-[11px] font-mono text-zinc-400 transition-colors hover:bg-white/[0.06] hover:text-zinc-100 cursor-pointer"
        >
          {copied ? (
            <>
              <Check className="h-3 w-3 text-sky-400" />
              <span className="text-sky-400">Copied</span>
            </>
          ) : (
            <>
              <Copy className="h-3 w-3" />
              <span>Copy</span>
            </>
          )}
        </button>
      </div>
      <pre className="overflow-x-auto p-4 text-[13px] leading-relaxed text-zinc-200 font-mono">
        <code>{code.trim()}</code>
      </pre>
    </div>
  );
}
