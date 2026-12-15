const WORDMARK_URL = `${import.meta.env.BASE_URL}aiobale-docs-wordmark.png`;

export function Wordmark({ decorative = false }: { decorative?: boolean }) {
  return (
    <img
      className="wordmark-image"
      src={WORDMARK_URL}
      width={960}
      height={141}
      alt={decorative ? "" : "aiobale docs"}
    />
  );
}
