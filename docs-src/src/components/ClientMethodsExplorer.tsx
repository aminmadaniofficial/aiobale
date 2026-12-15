import { useMemo, useState } from "react";
import { BracketsCurlyIcon as Braces } from "@phosphor-icons/react/dist/csr/BracketsCurly";
import { MagnifyingGlassIcon as Search } from "@phosphor-icons/react/dist/csr/MagnifyingGlass";
import { XIcon as X } from "@phosphor-icons/react/dist/csr/X";
import { CopyButton } from "./CopyButton";
import clientMethodsRaw from "@/data/clientMethods.json";

export default function ClientMethodsExplorer() {
  const [query, setQuery] = useState("");

  const filtered = useMemo(() => {
    const term = query.trim().toLowerCase();
    return clientMethodsRaw.filter(({ name, signature, doc }) =>
      [name, signature, doc].some((value) => value.toLowerCase().includes(term)),
    );
  }, [query]);

  return (
    <div className="reference-panel">
      <div className="reference-toolbar">
        <div className="search-field">
          <Search />
          <input type="search" value={query} onChange={(event) => setQuery(event.target.value)}
            aria-label="جست‌وجو در متدهای Client" placeholder="جست‌وجوی متد، مثل send_message" />
          {query && <button type="button" className="icon-button" aria-label="پاک کردن جست‌وجو" onClick={() => setQuery("")}><X /></button>}
        </div>
        <p className="reference-count" role="status">
          <bdi>{filtered.length}</bdi> از <bdi>{clientMethodsRaw.length}</bdi> متد
        </p>
      </div>

      <div className="reference-results" tabIndex={0} role="region" aria-label="نتایج متدهای Client">
        {filtered.length === 0 && <p className="reference-empty">متدی با این عبارت پیدا نشد.</p>}
        {filtered.map(({ name, signature, doc }) => (
          <div key={name} className="reference-row" dir="ltr" lang="en">
            <div className="reference-item">
              <h3><Braces /><code>{name}</code></h3>
              <p className="method-signature"><code>{signature}</code></p>
              {doc && <p className="method-doc" dir="auto">{doc}</p>}
            </div>
            <CopyButton text={signature} accessibleLabel={`Copy ${name} signature`} />
          </div>
        ))}
      </div>
    </div>
  );
}
