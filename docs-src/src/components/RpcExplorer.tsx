import { useMemo, useState } from "react";
import { Check, Copy, Search, Layers, Code2, ArrowRight } from "lucide-react";
import rpcCatalogRaw from "@/data/rpcCatalog.json";

interface RpcField {
  name: string;
  alias: string;
  type: string;
  required: boolean;
}

interface RpcMethod {
  className: string;
  methodName: string;
  returning: string;
  doc: string;
  fields: RpcField[];
}

interface RpcService {
  service: string;
  methods: RpcMethod[];
}

const rpcCatalog = rpcCatalogRaw as RpcService[];

export function RpcExplorer() {
  const [query, setQuery] = useState("");
  const [selectedService, setSelectedService] = useState<string>("all");
  const [copiedClass, setCopiedClass] = useState<string | null>(null);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return rpcCatalog
      .filter((s) => selectedService === "all" || s.service === selectedService)
      .map((s) => ({
        ...s,
        methods: q
          ? s.methods.filter(
              (m) =>
                m.className.toLowerCase().includes(q) ||
                m.methodName.toLowerCase().includes(q) ||
                m.doc.toLowerCase().includes(q) ||
                s.service.toLowerCase().includes(q) ||
                m.fields.some((f) => f.name.toLowerCase().includes(q))
            )
          : s.methods,
      }))
      .filter((s) => s.methods.length > 0);
  }, [query, selectedService]);

  const totalShown = useMemo(
    () => filtered.reduce((acc, s) => acc + s.methods.length, 0),
    [filtered]
  );

  const copySnippet = async (m: RpcMethod) => {
    const args = m.fields
      .slice(0, 4)
      .map((f) => `${f.name}=...`)
      .join(", ");
    const snippet = `from aiobale.methods import ${m.className}\n\nres = await client(${m.className}(${args}))`;
    await navigator.clipboard.writeText(snippet);
    setCopiedClass(m.className);
    setTimeout(() => setCopiedClass(null), 1600);
  };

  return (
    <div className="space-y-4">
      <div className="grid gap-3 sm:grid-cols-[1fr_260px]">
        <div className="relative">
          <Search className="pointer-events-none absolute right-3 top-1/2 h-4 w-4 -translate-y-1/2 text-zinc-500" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="جستجوی متد، سرویس، داک یا فیلد (مثلاً CreateTopic, Poll, Folder)..."
            className="h-10 w-full rounded-md border border-white/10 bg-[#1a1a1d] pr-9 pl-3 text-sm text-zinc-100 placeholder:text-zinc-500 focus:border-sky-400/70 focus:outline-none"
          />
        </div>
        <select
          value={selectedService}
          onChange={(e) => setSelectedService(e.target.value)}
          dir="ltr"
          className="h-10 rounded-md border border-white/10 bg-[#1a1a1d] px-3 text-xs font-mono text-zinc-200 focus:border-sky-400/70 focus:outline-none"
        >
          <option value="all">All Services ({rpcCatalog.length})</option>
          {rpcCatalog.map((s) => (
            <option key={s.service} value={s.service}>
              {s.service} ({s.methods.length})
            </option>
          ))}
        </select>
      </div>

      <div className="flex items-center justify-between text-xs text-zinc-400">
        <span>
          نمایش <strong className="text-zinc-100 font-mono">{totalShown}</strong> متد در{" "}
          <strong className="text-zinc-100 font-mono">{filtered.length}</strong> سرویس
        </span>
        {query && (
          <button
            onClick={() => {
              setQuery("");
              setSelectedService("all");
            }}
            className="text-sky-400 hover:underline cursor-pointer"
          >
            پاک کردن فیلتر
          </button>
        )}
      </div>

      <div className="max-h-[600px] space-y-6 overflow-y-auto border-y border-white/[0.08] py-4 pl-1">
        {filtered.slice(0, 30).map((svc) => (
          <div key={svc.service} className="space-y-1">
            <div
              dir="ltr"
              className="flex items-center justify-between border-b border-white/[0.08] pb-2"
            >
              <div className="flex items-center gap-2 font-mono text-xs font-semibold text-zinc-100">
                <Layers className="h-3.5 w-3.5 text-sky-400" />
                <span>{svc.service}</span>
              </div>
              <span className="font-mono text-[11px] text-zinc-500">
                {svc.methods.length} methods
              </span>
            </div>
            <div className="divide-y divide-white/[0.05]">
              {svc.methods.map((m) => (
                <div
                  key={`${svc.service}:${m.className}`}
                  dir="ltr"
                  className="flex flex-col gap-2 px-1 py-3 transition-colors hover:bg-white/[0.02] sm:flex-row sm:items-start sm:justify-between"
                >
                  <div className="min-w-0 space-y-1.5">
                    <div className="flex flex-wrap items-center gap-2">
                      <Code2 className="h-3.5 w-3.5 shrink-0 text-sky-400" />
                      <span className="font-mono text-xs font-semibold text-zinc-100">
                        {m.className}
                      </span>
                      {m.className !== m.methodName && (
                        <span className="font-mono text-[11px] text-zinc-500">
                          (RPC: {m.methodName})
                        </span>
                      )}
                      <span className="inline-flex items-center gap-1 font-mono text-[11px] text-zinc-400">
                        <ArrowRight className="h-3 w-3 text-zinc-600" />
                        <span className="text-sky-400">{m.returning}</span>
                      </span>
                    </div>

                    {m.doc && (
                      <p className="text-xs text-zinc-400 leading-relaxed">{m.doc}</p>
                    )}

                    {m.fields.length > 0 ? (
                      <div className="flex flex-wrap gap-1.5 pt-0.5">
                        {m.fields.map((f) => (
                          <span
                            key={`${f.alias}:${f.name}`}
                            className="inline-flex items-center gap-1 rounded bg-white/[0.04] px-2 py-0.5 font-mono text-[11px] text-zinc-300"
                          >
                            <span className="text-sky-400">#{f.alias}</span>
                            <span>{f.name}</span>
                            <span className="text-zinc-500">: {f.type}</span>
                            {f.required && <span className="text-amber-400">*</span>}
                          </span>
                        ))}
                      </div>
                    ) : (
                      <span className="inline-block font-mono text-[11px] text-zinc-500">
                        No required parameters
                      </span>
                    )}
                  </div>

                  <button
                    onClick={() => copySnippet(m)}
                    className="inline-flex shrink-0 items-center gap-1.5 self-start rounded px-2.5 py-1 font-mono text-[11px] text-zinc-400 transition-colors hover:bg-white/[0.06] hover:text-zinc-100 cursor-pointer"
                  >
                    {copiedClass === m.className ? (
                      <>
                        <Check className="h-3 w-3 text-sky-400" />
                        <span className="text-sky-400">Copied</span>
                      </>
                    ) : (
                      <>
                        <Copy className="h-3 w-3" />
                        <span>Snippet</span>
                      </>
                    )}
                  </button>
                </div>
              ))}
            </div>
          </div>
        ))}
        {filtered.length > 30 && (
          <p className="py-2 text-center text-xs text-zinc-500">
            برای مشاهده سایر سرویس‌ها، نام سرویس را از منوی بالا انتخاب یا جستجو کنید.
          </p>
        )}
      </div>
    </div>
  );
}
