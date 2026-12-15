import { useMemo, useRef, useState } from "react";
import { ArrowRightIcon as ArrowRight } from "@phosphor-icons/react/dist/csr/ArrowRight";
import { CaretDownIcon as ChevronDown } from "@phosphor-icons/react/dist/csr/CaretDown";
import { CodeIcon as CodeXml } from "@phosphor-icons/react/dist/csr/Code";
import { NetworkIcon as Network } from "@phosphor-icons/react/dist/csr/Network";
import { MagnifyingGlassIcon as Search } from "@phosphor-icons/react/dist/csr/MagnifyingGlass";
import { SlidersHorizontalIcon as SlidersHorizontal } from "@phosphor-icons/react/dist/csr/SlidersHorizontal";
import { CopyButton } from "./CopyButton";
import rpcCatalog from "@/data/rpcCatalog.json";

const SERVICE_BATCH = 12;

export default function RpcExplorer() {
  const [query, setQuery] = useState("");
  const [selectedService, setSelectedService] = useState("all");
  const [serviceLimit, setServiceLimit] = useState(SERVICE_BATCH);
  const results = useRef<HTMLDivElement>(null);

  const filtered = useMemo(() => {
    const term = query.trim().toLowerCase();
    return rpcCatalog
      .filter(({ service }) => selectedService === "all" || service === selectedService)
      .map(({ service, methods }) => ({
        service,
        methods: methods.filter(({ className, methodName, doc, fields }) =>
          [className, methodName, doc, service].some((value) => value.toLowerCase().includes(term)) ||
          fields.some(({ name, type }) => [name, type].some((value) => value.toLowerCase().includes(term))),
        ),
      }))
      .filter(({ methods }) => methods.length > 0);
  }, [query, selectedService]);

  const totalFound = filtered.reduce((count, { methods }) => count + methods.length, 0);

  function showMoreServices() {
    const nextIndex = serviceLimit;
    setServiceLimit(serviceLimit + SERVICE_BATCH);
    requestAnimationFrame(() => {
      const heading = results.current?.children[nextIndex]?.querySelector<HTMLElement>("h3");
      heading?.focus({ preventScroll: true });
      heading?.scrollIntoView({ block: "nearest" });
    });
  }

  return (
    <div className="reference-panel">
      <div className="reference-toolbar">
        <div className="rpc-filters">
          <div className="search-field">
            <Search />
            <input type="search" value={query} onChange={(event) => {
              setQuery(event.target.value);
              setServiceLimit(SERVICE_BATCH);
            }} aria-label="جست‌وجو در متدهای RPC" placeholder="جست‌وجوی متد، سرویس یا فیلد" />
          </div>
          <div className="service-select">
            <SlidersHorizontal />
            <select value={selectedService} onChange={(event) => {
              setSelectedService(event.target.value);
              setServiceLimit(SERVICE_BATCH);
            }} aria-label="فیلتر بر اساس سرویس">
              <option value="all">همهٔ سرویس‌ها ({rpcCatalog.length})</option>
              {rpcCatalog.map(({ service, methods }) => (
                <option key={service} value={service} dir="ltr">{service} ({methods.length})</option>
              ))}
            </select>
            <ChevronDown />
          </div>
        </div>
        <div className="reference-meta">
          <p className="reference-count" role="status">
            <bdi>{totalFound}</bdi> متد در <bdi>{filtered.length}</bdi> سرویس
          </p>
          {(query || selectedService !== "all") && (
            <button type="button" className="text-button" onClick={() => {
              setQuery("");
              setSelectedService("all");
              setServiceLimit(SERVICE_BATCH);
            }}>پاک کردن فیلتر</button>
          )}
        </div>
      </div>

      <div ref={results} className="reference-results rpc-results" tabIndex={0} role="region" aria-label="نتایج متدهای RPC">
        {filtered.length === 0 && <p className="reference-empty">متد یا سرویسی با این فیلتر پیدا نشد.</p>}
        {filtered.slice(0, serviceLimit).map(({ service, methods }) => (
          <div key={service} className="rpc-service" dir="ltr" lang="en">
            <h3 className="rpc-service-heading" tabIndex={-1}><Network /><code>{service}</code><span>{methods.length} methods</span></h3>
            {methods.map(({ className, methodName, returning, doc, fields }) => {
              const required = fields.filter((field) => field.required);
              const snippetFields = required.length > 0 ? required : fields.slice(0, 4);
              const args = snippetFields.map(({ name }) => `${name}=...`).join(", ");
              const snippet = `from aiobale.methods import ${className}\n\nres = await client(${className}(${args}))`;
              return (
                <div key={`${className}:${methodName}`} className="reference-row">
                  <div className="reference-item">
                    <h4>
                      <CodeXml /><code>{className}</code>
                      {className !== methodName && <span className="rpc-alias">RPC: {methodName}</span>}
                      <span className="rpc-return"><ArrowRight /><code>{returning}</code></span>
                    </h4>
                    {doc && <p className="method-doc" dir="auto">{doc}</p>}
                    {fields.length === 0 ? (
                      <p className="rpc-alias">No parameters</p>
                    ) : (
                      <div className="rpc-fields">
                        {fields.map(({ alias, name, type, required }) => (
                          <code key={`${alias}:${name}`}>
                            <span>#{alias}</span> {name}<span>: {type}</span>
                            {required && <abbr title="Required"> *</abbr>}
                          </code>
                        ))}
                      </div>
                    )}
                  </div>
                  <CopyButton text={snippet} label="Snippet" accessibleLabel={`Copy ${className} snippet`} />
                </div>
              );
            })}
          </div>
        ))}
      </div>
      {filtered.length > serviceLimit && (
        <div className="reference-pagination">
          <span>نمایش <bdi>{serviceLimit}</bdi> از <bdi>{filtered.length}</bdi> سرویس</span>
          <button type="button" className="action action-secondary" onClick={showMoreServices}>
            سرویس‌های بیشتر <ChevronDown />
          </button>
        </div>
      )}
    </div>
  );
}
