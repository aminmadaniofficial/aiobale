import { useMemo } from "react";
import { FileCodeIcon as FileCode2 } from "@phosphor-icons/react/dist/csr/FileCode";
import { TerminalIcon as Terminal } from "@phosphor-icons/react/dist/csr/Terminal";
import hljs from "highlight.js/lib/core";
import bash from "highlight.js/lib/languages/bash";
import python from "highlight.js/lib/languages/python";
import { CopyButton } from "./CopyButton";

hljs.registerLanguage("bash", bash);
hljs.registerLanguage("python", python);

interface CodeBlockProps {
  code: string;
  language?: "python" | "bash";
  filename?: string;
  lineNumbers?: boolean;
}

export function CodeBlock({ code, language = "python", filename, lineNumbers }: CodeBlockProps) {
  const source = code.trim();
  const highlighted = useMemo(() => hljs.highlight(source, { language }).value, [source, language]);
  const Icon = language === "bash" ? Terminal : FileCode2;

  return (
    <div className="code-block" dir="ltr" lang="en">
      <div className="code-header">
        <span className="code-filename"><Icon />{filename ?? "Shell"}</span>
        <CopyButton text={source} accessibleLabel={`Copy ${filename ?? language} code`} />
      </div>
      <pre className="code-scroll" tabIndex={0} aria-label={filename ?? language}>
        {lineNumbers && (
          <span className="code-line-numbers" aria-hidden="true">
            {Array.from({ length: source.split("\n").length }, (_, index) => index + 1).join("\n")}
          </span>
        )}
        <code dangerouslySetInnerHTML={{ __html: highlighted }} />
      </pre>
    </div>
  );
}
