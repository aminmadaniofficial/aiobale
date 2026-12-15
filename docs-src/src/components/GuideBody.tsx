import { CodeBlock } from "@/components/CodeBlock";
import type { GuideBlock } from "@/data/guides";

function InlineCode({ text }: { text: string }) {
  return text.split(/(`[^`]+`)/g).map((part, index) =>
    index % 2 === 1 ? <code dir="ltr" key={index}>{part.slice(1, -1)}</code> : part,
  );
}

export function GuideBody({ blocks }: { blocks: GuideBlock[] }) {
  return (
    <div className="guide-body">
      {blocks.map(({ title, paragraphs, bullets, example }) => (
        <div className="guide-block" key={title}>
          <h3>{title}</h3>
          {paragraphs?.map((text) => <p key={text}><InlineCode text={text} /></p>)}
          {bullets && (
            <ul>
              {bullets.map((text) => <li key={text}><InlineCode text={text} /></li>)}
            </ul>
          )}
          {example && <CodeBlock {...example} />}
        </div>
      ))}
    </div>
  );
}
