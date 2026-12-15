import { useMemo, useState } from "react";
import { Check, Copy, Search, Terminal } from "lucide-react";
import clientMethodsRaw from "@/data/clientMethods.json";

interface ClientMethod {
  name: string;
  signature: string;
  doc: string;
}

const clientMethods = clientMethodsRaw as ClientMethod[];

export function ClientMethodsExplorer() {
  const [query, setQuery] = useState("");
  const [copiedName, setCopiedName] = useState<string | null>(null);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return clientMethods;
    return clientMethods.filter(
      (m) =>
        m.name.toLowerCase().includes(q) ||
        m.signature.toLowerCase().includes(q) ||
        m.doc.toLowerCase().includes(q)
    );
  }, [query]);

  const copySig = async (m: ClientMethod) => {
    await navigator.clipboard.writeText(m.signature);
    setCopiedName(m.name);
    setTimeout(() => setCopiedName(null), 1500);
  };

  return (
    <div className="space-y-4">
      <div className="relative">
        <Search className="pointer-events-none absolute right-3 top-1/2 h-4 w-4 -translate-y-1/2 text-zinc-500" />
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder={`جستجو در ${clientMethods.length} متد Client (مثلاً send_message, upload_file, load_folders)...`}
          className="h-10 w-full rounded-md border border-white/10 bg-[#1a1a1d] pr-9 pl-3 text-sm text-zinc-100 placeholder:text-zinc-500 focus:border-sky-400/70 focus:outline-none"
        />
      </div>

      <div className="text-xs text-zinc-400">
        نمایش <strong className="font-mono text-zinc-100">{filtered.length}</strong> از{" "}
        <strong className="font-mono text-zinc-100">{clientMethods.length}</strong> متد سطح بالای{" "}
        <span className="font-mono text-zinc-200">Client</span>
      </div>

      <div className="max-h-[460px] divide-y divide-white/[0.06] overflow-y-auto border-y border-white/[0.08]">
        {filtered.map((m) => (
          <div
            key={m.name}
            dir="ltr"
            className="flex flex-col gap-2 py-3.5 transition-colors hover:bg-white/[0.02] sm:flex-row sm:items-start sm:justify-between px-2"
          >
            <div className="min-w-0 space-y-1">
              <div className="flex items-center gap-2 font-mono text-xs font-semibold text-sky-400">
                <Terminal className="h-3.5 w-3.5 shrink-0" />
                <span>{m.name}</span>
              </div>
              <pre className="overflow-x-auto whitespace-pre-wrap break-all font-mono text-[11px] text-zinc-200">
                {m.signature}
              </pre>
              {m.doc && <p className="text-xs text-zinc-400">{m.doc}</p>}
            </div>
            <button
              onClick={() => copySig(m)}
              className="inline-flex shrink-0 items-center gap-1.5 self-start rounded px-2.5 py-1 font-mono text-[11px] text-zinc-400 hover:bg-white/[0.06] hover:text-zinc-100 cursor-pointer"
            >
              {copiedName === m.name ? (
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
        ))}
      </div>
    </div>
  );
}
