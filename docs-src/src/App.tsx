import { lazy, Suspense, useEffect, useRef, useState, type FormEvent, type MouseEvent } from "react";
import { m, useReducedMotion } from "motion/react";
import type { Icon } from "@phosphor-icons/react";
import { ArrowLeftIcon as ArrowLeft } from "@phosphor-icons/react/dist/csr/ArrowLeft";
import { BookOpenIcon as BookOpen } from "@phosphor-icons/react/dist/csr/BookOpen";
import { CodeIcon as CodeXml } from "@phosphor-icons/react/dist/csr/Code";
import { ArrowUpRightIcon as ExternalLink } from "@phosphor-icons/react/dist/csr/ArrowUpRight";
import { GitCommitIcon as GitCommitHorizontal } from "@phosphor-icons/react/dist/csr/GitCommit";
import { GithubLogoIcon as GitHubIcon } from "@phosphor-icons/react/dist/csr/GithubLogo";
import { StackIcon as Layers } from "@phosphor-icons/react/dist/csr/Stack";
import { ListIcon as Menu } from "@phosphor-icons/react/dist/csr/List";
import { MegaphoneSimpleIcon as Megaphone } from "@phosphor-icons/react/dist/csr/MegaphoneSimple";
import { ChatCircleIcon as MessageCircle } from "@phosphor-icons/react/dist/csr/ChatCircle";
import { NetworkIcon as Network } from "@phosphor-icons/react/dist/csr/Network";
import { PackageIcon as PyPIIcon } from "@phosphor-icons/react/dist/csr/Package";
import { GitBranchIcon as Route } from "@phosphor-icons/react/dist/csr/GitBranch";
import { MagnifyingGlassIcon as Search } from "@phosphor-icons/react/dist/csr/MagnifyingGlass";
import { ShieldCheckIcon as ShieldCheck } from "@phosphor-icons/react/dist/csr/ShieldCheck";
import { TerminalIcon as Terminal } from "@phosphor-icons/react/dist/csr/Terminal";
import { WrenchIcon as Wrench } from "@phosphor-icons/react/dist/csr/Wrench";
import { XIcon as X } from "@phosphor-icons/react/dist/csr/X";
import { LightningIcon as Zap } from "@phosphor-icons/react/dist/csr/Lightning";
import { Dialog, DialogClose, DialogContent, DialogTitle, DialogTrigger } from "@/components/ui/dialog";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { CodeBlock } from "@/components/CodeBlock";
import { GuideBody } from "@/components/GuideBody";
import { GUIDES, QUICKSTART_STEPS, RPC_EXAMPLE } from "@/data/guides";
import { CopyButton } from "@/components/CopyButton";
import { Wordmark } from "@/components/Wordmark";
import { CODE_INSTALL_PIP, CODE_INSTALL_UV, CODE_QUICKSTART, DOC_SECTIONS, type DocSection } from "@/data/sections";

const ClientMethodsExplorer = lazy(() => import("@/components/ClientMethodsExplorer"));
const RpcExplorer = lazy(() => import("@/components/RpcExplorer"));

const GITHUB_URL = "https://github.com/aminmadaniofficial/aiobale";
const PYPI_URL = "https://pypi.org/project/aiobale-py/";
const BALE_URL = "https://ble.ir/aiobalepy";
const VERSION = DOC_SECTIONS[0].badge;
const sectionIcons: Record<string, Icon> = {
  overview: BookOpen, quickstart: Terminal, auth: ShieldCheck, architecture: Layers,
  routing: Route, fsm: Layers, messaging: MessageCircle, media: Terminal, tools: Wrench,
  deployment: Network, troubleshooting: Wrench, "android-transport": ShieldCheck,
  "client-methods": CodeXml, "rpc-explorer": Network, changelog: GitCommitHorizontal,
};
const groupLabels: Record<DocSection["group"], string> = {
  start: "شروع کار", guides: "راهنماهای عملی", reference: "مرجع و انتشار",
};

function normalizeSearch(text: string) {
  return text.toLowerCase().replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/‌/g, " ");
}

const searchIndex = DOC_SECTIONS.map((section) => {
  const guide = GUIDES.find(({ id }) => id === section.id);
  const blocks = guide?.blocks ?? (section.id === "quickstart" ? QUICKSTART_STEPS : []);
  const headline = normalizeSearch(`${section.title} ${section.id}`);
  const body = normalizeSearch([
    headline, section.badge, section.keywords, guide?.intro,
    ...blocks.flatMap(({ title, paragraphs = [], bullets = [] }) => [title, ...paragraphs, ...bullets]),
  ].join(" "));

  return { section, headline, body };
});

function findDocSections(query: string) {
  const terms = normalizeSearch(query).trim().split(/\s+/).filter(Boolean);
  if (terms.length === 0) return DOC_SECTIONS;

  return searchIndex
    .filter(({ body }) => terms.every((term) => body.includes(term)))
    .map(({ section, headline }) => ({
      section,
      score: terms.filter((term) => headline.includes(term)).length,
    }))
    .sort((first, second) => second.score - first.score)
    .map(({ section }) => section);
}


const projectStats = [
  { label: "گروه‌های سرویس در کاتالوگ وب", value: "54" },
  { label: "متدهای Protobuf", value: "730" },
  { label: "متدهای سطح بالای Client", value: "134" },
  { label: "نسخهٔ همگام با وب", value: "193962" },
] as const;

const entrance = {
  hidden: { opacity: 0, y: 10 },
  visible: { opacity: 1, y: 0 },
};
const entranceEase = [0.22, 1, 0.36, 1] as const;

const HERO_CODE = `import asyncio
from aiobale import Client, Dispatcher
from aiobale.filters import Command

dp = Dispatcher()

@dp.message(Command("start"))
async def on_start(message):
    await message.reply("سلام، بله!")

client = Client(dp)
asyncio.run(client.start())`;

function DocsNavigation({ activeId, onNavigate }: {
  activeId: string;
  onNavigate: (event: MouseEvent<HTMLAnchorElement>, id: string) => void;
}) {
  return (
    <nav className="docs-nav" aria-label="فهرست مستندات">
      {Object.entries(groupLabels).map(([group, label]) => (
        <div className="nav-group" key={group}>
          <p className="nav-label">{label}</p>
          {DOC_SECTIONS.filter((section) => section.group === group).map(({ id, title, badge }) => {
            const Icon = sectionIcons[id] ?? BookOpen;
            return (
              <a
                key={id}
                href={`#${id}`}
                className="nav-link"
                aria-current={activeId === id ? "location" : undefined}
                onClick={(event) => onNavigate(event, id)}
              >
                <Icon />
                <span>{title}</span>
                {badge && id !== "overview" && <bdi className="nav-count">{badge}</bdi>}
              </a>
            );
          })}
        </div>
      ))}
      <div className="nav-group nav-community">
        <p className="nav-label">جامعه و پشتیبانی</p>
        <a className="nav-link" href={BALE_URL} target="_blank" rel="noreferrer">
          <Megaphone /><span>کانال رسمی بله</span><ExternalLink className="nav-external" />
        </a>
        <a className="nav-link" href={`${BALE_URL}_chat`} target="_blank" rel="noreferrer">
          <MessageCircle /><span>گروه گفتگو</span><ExternalLink className="nav-external" />
        </a>
      </div>
    </nav>
  );
}

export function App() {
  const reduceMotion = useReducedMotion();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const [activeId, setActiveId] = useState("overview");
  const navigationTarget = useRef<string | null>(null);
  const searchTrigger = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        setMobileMenuOpen(false);
        setSearchOpen((open) => !open);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  useEffect(() => {
    const sections = DOC_SECTIONS.flatMap(({ id }) => document.getElementById(id) ?? []).reverse();
    let frame = 0;
    const updateActiveSection = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        const readingLine = Math.min(window.innerHeight * 0.3, 180);
        const current = sections.find((section) => section.getBoundingClientRect().top <= readingLine);
        const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
        setActiveId((atEnd ? sections[0] : current)?.id ?? "overview");
      });
    };
    if (location.hash) {
      const initialSection = sections.find(({ id }) => `#${id}` === location.hash);
      initialSection?.scrollIntoView({ behavior: "instant" });
    }
    updateActiveSection();
    window.addEventListener("scroll", updateActiveSection, { passive: true });
    window.addEventListener("resize", updateActiveSection);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener("scroll", updateActiveSection);
      window.removeEventListener("resize", updateActiveSection);
    };
  }, []);

  function jumpTo(id: string) {
    const section = document.getElementById(id);
    if (!section) return;
    setActiveId(id);
    if (location.hash !== `#${id}`) history.pushState(null, "", `#${id}`);
    section.querySelector<HTMLElement>("h1, h2")?.focus({ preventScroll: true });
    section.scrollIntoView();
  }

  function onNavigate(event: MouseEvent<HTMLAnchorElement>, id: string) {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (searchOpen || mobileMenuOpen) {
      navigationTarget.current = id;
      setSearchOpen(false);
      setMobileMenuOpen(false);
      return;
    }
    jumpTo(id);
  }

  function onDialogClose(event: Event, restoreSearch = false) {
    if (navigationTarget.current) {
      event.preventDefault();
      const id = navigationTarget.current;
      navigationTarget.current = null;
      requestAnimationFrame(() => jumpTo(id));
    } else if (restoreSearch) {
      event.preventDefault();
      searchTrigger.current?.focus();
    }
  }

  const searchResults = findDocSections(searchQuery);

  function submitSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!searchResults[0]) return;
    navigationTarget.current = searchResults[0].id;
    setSearchOpen(false);
  }

  return (
    <>
      <a href="#main-content" className="skip-link">پرش به محتوای مستندات</a>
      <header className="site-header">
        <div className="site-header-inner">
          <div className="header-brand">
            <Dialog open={mobileMenuOpen} onOpenChange={setMobileMenuOpen}>
              <DialogTrigger asChild>
                <button type="button" className="icon-button mobile-nav-trigger" aria-label="باز کردن فهرست">
                  <Menu />
                </button>
              </DialogTrigger>
              <DialogContent open={mobileMenuOpen} placement="drawer" className="mobile-drawer" aria-describedby={undefined} onCloseAutoFocus={(event) => onDialogClose(event)}>
                <div className="drawer-header">
                  <DialogTitle>
                    <Wordmark decorative />
                    <span className="sr-only">مستندات</span>
                  </DialogTitle>
                  <DialogClose asChild>
                    <button type="button" className="icon-button" aria-label="بستن فهرست"><X /></button>
                  </DialogClose>
                </div>
                <DocsNavigation activeId={activeId} onNavigate={onNavigate} />
              </DialogContent>
            </Dialog>
            <a href="#overview" className="wordmark" dir="ltr" lang="en" onClick={(event) => onNavigate(event, "overview")}>
              <Wordmark />
            </a>
          </div>

          <Dialog open={searchOpen} onOpenChange={setSearchOpen}>
            <DialogTrigger asChild>
              <button ref={searchTrigger} type="button" className="search-trigger" aria-label="جست‌وجو در مستندات" aria-keyshortcuts="Control+k Meta+k">
                <Search />
                <span>جست‌وجو در مستندات</span>
                <kbd dir="ltr">Ctrl K</kbd>
              </button>
            </DialogTrigger>
            <DialogContent open={searchOpen} className="search-dialog" aria-describedby={undefined} onCloseAutoFocus={(event) => onDialogClose(event, true)}>
              <DialogTitle className="sr-only">جست‌وجو در مستندات</DialogTitle>
              <form className="search-form" onSubmit={submitSearch}>
                <Search />
                <input autoFocus value={searchQuery} onChange={(event) => setSearchQuery(event.target.value)}
                  aria-label="نام بخش مستندات" placeholder="نام بخش را وارد کنید…" />
                <DialogClose asChild>
                  <button type="button" className="icon-button" aria-label="بستن جست‌وجو"><X /></button>
                </DialogClose>
              </form>
              <div className="search-results">
                {searchResults.length === 0 && <p role="status">بخشی با این عبارت پیدا نشد.</p>}
                {searchResults.map(({ id, title }) => {
                  const Icon = sectionIcons[id] ?? BookOpen;
                  return (
                    <a key={id} className="nav-link" href={`#${id}`} onClick={(event) => onNavigate(event, id)}>
                      <Icon /><span>{title}</span><ArrowLeft className="nav-external" />
                    </a>
                  );
                })}
              </div>
            </DialogContent>
          </Dialog>

          <div className="header-links" dir="ltr" lang="en">
            <a className="icon-button" aria-label="GitHub" href={GITHUB_URL} target="_blank" rel="noreferrer"><GitHubIcon /></a>
            <a className="icon-button" aria-label="PyPI" href={PYPI_URL} target="_blank" rel="noreferrer"><PyPIIcon /></a>
            <a className="header-version" href="#changelog" onClick={(event) => onNavigate(event, "changelog")}>{VERSION}</a>
          </div>
        </div>
      </header>

      <div className="docs-layout">
        <aside className="desktop-sidebar">
          <DocsNavigation activeId={activeId} onNavigate={onNavigate} />
        </aside>

        <main id="main-content" className="docs-main" tabIndex={-1}>
          <section id="overview" className="overview">
            <div className="hero">
              <m.div className="hero-copy" variants={entrance} initial={reduceMotion ? false : "hidden"}
                animate="visible" transition={{ duration: .58, ease: entranceEase }}>
                <p className="hero-kicker" dir="ltr" lang="en">Async Python SDK</p>
                <h1 tabIndex={-1}>ساخت ربات و کلاینت<br className="hero-break" /> برای پیام‌رسان بله</h1>
                <p className="hero-summary">
                  <bdi lang="en">aiobale</bdi> یک کتابخانهٔ ناهمگام پایتون با الهام از <bdi lang="en">aiogram</bdi> است.
                  از طریق <bdi lang="en">WebSocket</bdi> و <bdi lang="en">gRPC-Web</bdi> مستقیم با پروتکل باینری بله ارتباط برقرار کنید.
                </p>
                <div className="hero-actions">
                  <a className="action action-primary" href="#quickstart" onClick={(event) => onNavigate(event, "quickstart")}>
                    شروع سریع <ArrowLeft />
                  </a>
                  <a className="action action-secondary" href="#client-methods" onClick={(event) => onNavigate(event, "client-methods")}>
                    <CodeXml /> مرجع API
                  </a>
                </div>
              </m.div>

              <m.div className="hero-preview" variants={entrance} initial={reduceMotion ? false : "hidden"}
                animate="visible" transition={{ duration: .6, delay: .055, ease: entranceEase }}>
                <CodeBlock code={HERO_CODE} filename="bot.py" lineNumbers />
              </m.div>
            </div>

            <m.dl className="project-stats" initial={reduceMotion ? false : "hidden"} animate="visible">
              {projectStats.map(({ label, value }, index) => (
                <m.div key={label} variants={entrance}
                  transition={{ duration: .54, delay: .09 + index * .045, ease: entranceEase }}>
                  <dt>{label}</dt>
                  <dd><bdi>{value}</bdi></dd>
                </m.div>
              ))}
            </m.dl>

            <div className="overview-details">
              <div className="feature-list">
                <div className="feature">
                  <span className="feature-icon"><Zap weight="duotone" /></span>
                  <div><h2>ارتباط مستقیم با بله</h2><p>سریال‌سازی باینری با <bdi>Pydantic v2</bdi> و <bdi>aiohttp</bdi> از طریق <bdi lang="en"><code>wss://next-ws.bale.ai/ws/</code></bdi>.</p></div>
                </div>
                <div className="feature">
                  <span className="feature-icon"><Route weight="duotone" /></span>
                  <div><h2>مسیریابی و مدیریت وضعیت</h2><p>هندلرهای ماژولار، فیلترهای <bdi>F</bdi>، میدلورها و ذخیرهٔ وضعیت در حافظه یا <bdi>SQLite</bdi>.</p></div>
                </div>
                <div className="feature">
                  <span className="feature-icon"><ShieldCheck weight="duotone" /></span>
                  <div><h2>آزمایش‌شده روی سرور بله</h2><p>ارسال پیام، گروه، کانال، دیدگاه، انتقال فایل، پوشه‌ها و نظرسنجی.</p></div>
                </div>
              </div>
              <div className="install-guide">
                <div className="install-guide-heading">
                  <h2><Terminal weight="duotone" /> نصب از <bdi>PyPI</bdi></h2>
                  <bdi lang="en">Python ≥ 3.8</bdi>
                </div>
                <div className="install-command" dir="ltr" lang="en">
                  <code>{CODE_INSTALL_PIP}</code>
                  <CopyButton text={CODE_INSTALL_PIP} accessibleLabel="Copy install command" />
                </div>
                <a className="install-details" href="#quickstart" onClick={(event) => onNavigate(event, "quickstart")}>
                  راهنمای نصب و احراز هویت <ArrowLeft />
                </a>
              </div>
            </div>

            <p className="project-history">
              توسعه، همگام‌سازی با نسخهٔ جدید وب بله و گسترش به ۶۲ سرویس و ۷۳۰ متد توسط <strong>محمدامین مدنی محمدی</strong> انجام شده است.
            </p>
          </section>

          <section id="quickstart" className="doc-section">
            <div className="section-label" lang="en"><Terminal /><span>QUICKSTART</span></div>
            <h2 tabIndex={-1}>نصب و ساخت اولین ربات</h2>
            <p className="doc-intro">
              کتابخانه از PyPI با نام <bdi><code>aiobale-py</code></bdi> نصب می‌شود و در کد با نام{" "}
              <bdi><code>aiobale</code></bdi> وارد می‌شود. فرادادهٔ بسته حداقل Python 3.8 را اعلام می‌کند.
            </p>
            <Tabs dir="ltr" defaultValue="pip" className="install-tabs">
              <TabsList aria-label="مدیر بسته">
                <TabsTrigger value="pip" className="font-mono">pip</TabsTrigger>
                <TabsTrigger value="uv" className="font-mono">uv</TabsTrigger>
              </TabsList>
              <TabsContent value="pip"><CodeBlock code={CODE_INSTALL_PIP} language="bash" /></TabsContent>
              <TabsContent value="uv"><CodeBlock code={CODE_INSTALL_UV} language="bash" /></TabsContent>
            </Tabs>
            <CodeBlock code={CODE_QUICKSTART} filename="bot.py" />
            <GuideBody blocks={QUICKSTART_STEPS} />
          </section>

          {GUIDES.map(({ id, label, title, intro, blocks }) => {
            const Icon = sectionIcons[id] ?? BookOpen;
            return (
              <section key={id} id={id} className="doc-section">
                <div className="section-label" lang="en"><Icon /><span>{label}</span></div>
                <h2 tabIndex={-1}>{title}</h2>
                <p className="doc-intro">{intro}</p>
                <GuideBody blocks={blocks} />
              </section>
            );
          })}

          {/* Full Client Methods Reference */}
          <section id="client-methods" className="doc-section">
            <div className="section-label" lang="en">
              <CodeXml />
              <span>CLIENT API</span>
            </div>
            <h2 tabIndex={-1}>مرجع کامل متدهای سطح بالای Client</h2>
            <p className="doc-intro">
              نام، امضا و توضیح ۱۳۳ متد عمومی <bdi><code>Client</code></bdi> در نسخهٔ ۰٫۴٫۱ را جست‌وجو کنید.
              برای عملیات پرکاربرد مثل ارسال پیام، تاریخچه و فایل، ابتدا سراغ این مرجع بروید.
              بعضی خروجی‌ها مدل اختصاصی دارند و بعضی روی <bdi><code>DefaultResponse</code></bdi> تعریف شده‌اند.
            </p>
            <Suspense fallback={<p className="reference-loading" role="status">در حال بارگذاری متدهای Client…</p>}>
              <ClientMethodsExplorer />
            </Suspense>
          </section>

          {/* Interactive RPC Explorer */}
          <section id="rpc-explorer" className="doc-section">
            <div className="section-label" lang="en">
              <Network />
              <span>RPC EXPLORER</span>
            </div>
            <h2 tabIndex={-1}>مرجع ۷۳۰ متد RPC</h2>
            <p className="doc-intro">
              کاتالوگ وب ۷۳۰ مدل را در ۵۴ گروه سرویس نشان می‌دهد. enum کتابخانه ۶۲ نام سرویس دارد.
              این دو شمارش مجموعه‌های متفاوتی را توصیف می‌کنند و وجود مدل در کاتالوگ، اجرای موفق آن با هر حساب را تضمین نمی‌کند.
            </p>
            <GuideBody blocks={[{
              title: "فراخوانی مستقیم یک متد",
              paragraphs: [
                "کلاس موردنیاز را از `aiobale.methods` وارد کنید. شمارهٔ کنار هر پارامتر alias پروتکل Protobuf است. در سازندهٔ پایتون از نام فیلد استفاده کنید. ستاره فیلد الزامی را در مدل نشان می‌دهد و علامت سه‌نقطه در نمونهٔ کپی‌شده باید با مقدار واقعی جایگزین شود.",
              ],
              example: { filename: "rpc.py", code: RPC_EXAMPLE },
            }]} />
            <Suspense fallback={<p className="reference-loading reference-loading-rpc" role="status">در حال بارگذاری سرویس‌های RPC…</p>}>
              <RpcExplorer />
            </Suspense>
          </section>

          {/* Unboxed Timeline Changelog */}
          <section id="changelog" className="doc-section">
            <div className="section-label" lang="en">
              <GitCommitHorizontal className="h-4 w-4" />
              <span>CHANGELOG</span>
            </div>
            <h2 tabIndex={-1}>تغییرات نسخه جدید</h2>
            <div className="release-timeline">
              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.6.3</span>
                  <span className="release-label" lang="en">Latest</span>
                </div>
                <ul className="release-notes">
                  <li>
                    اختیاری کردن <span className="font-mono text-zinc-200">cryptography</span> تحت اکسترای <span className="font-mono">aiobale-py[android]</span> با lazy import؛ نصب پیش‌فرض وب‌محور روی <span className="font-mono">Pydroid 3</span> و <span className="font-mono">Termux</span> بدون نیاز به کامپایل Rust/OpenSSL.
                  </li>
                  <li>
                    رفع باگ ولیدیشن <span className="font-mono text-zinc-200">MessageReactions.date</span> هنگام حذف فیلد صفر در پاسخ سرور بله (<span className="font-mono">Field(0, alias="2")</span>).
                  </li>
                  <li>
                    ارسال <span className="font-mono text-zinc-200">get_link_preview</span> روی ترنسپورت وب از طریق HTTP به‌جای WebSocket برای جلوگیری از تایم‌اوت (۱۰۴ تست پاس‌شده).
                  </li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.6.2</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    تشخیص خودکار سیستم‌عامل و همگام‌سازی <span className="font-mono text-zinc-200">DEFAULT_USER_AGENT</span>، <span className="font-mono text-zinc-200">device_title</span> و <span className="font-mono">browser_version</span> داخل <span className="font-mono">_get_meta()</span> با <span className="font-mono">user_agent</span> واقعی کاربر.
                  </li>
                  <li>
                    قابل‌تنظیم شدن متادیتای وب در <span className="font-mono text-zinc-200">BaseSession</span> / <span className="font-mono text-zinc-200">AiohttpSession</span> (<span className="font-mono">app_version</span>، <span className="font-mono">browser_type</span>، <span className="font-mono">browser_version</span>، <span className="font-mono">os_type</span>) و فیکس <span className="font-mono">_post_raw_grpc()</span> برای ارسال هدرهای سشن.
                  </li>
                  <li>
                    فوروارد <span className="font-mono">user_agent</span> از <span className="font-mono">Client(transport="android")</span> به <span className="font-mono">ActorTcpSession</span>، ذخیره/بازیابی <span className="font-mono">user_agent</span> و <span className="font-mono">device_model</span>، یکدست‌سازی ثابت‌های اندروید و <span className="font-mono">ANDROID_ENDPOINTS</span>، و همگام‌سازی <span className="font-mono">__version__</span> (۱۰۲ تست پاس‌شده).
                  </li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.6.1</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    رفع باگ هاردکد بودن <span className="font-mono text-zinc-200">device_hash</span> مشترک بین همه‌ی نصب‌ها در <span className="font-mono">start_phone_auth()</span>؛ از این نسخه برای هر سشن یک <span className="font-mono">uuid4()</span> یکتا تولید می‌شود.
                  </li>
                  <li>
                    ذخیره و بازیابی <span className="font-mono text-zinc-200">device_hash</span> یکتا در <span className="font-mono">ActorTcpSession.save_session()</span> / <span className="font-mono">load_session()</span>.
                  </li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.6.0</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    پیاده‌سازی کامل ترنسپورت نیتیو اندروید (<span className="font-mono text-zinc-200">ActorTcpSession</span> / <span className="font-mono">transport="android"</span>) روی TCP+TLS با Handshake <span className="font-mono">(7, 7, 0)</span>، تبادل کلید DH (<span className="font-mono">bale_prf</span>) و رمزنگاری <span className="font-mono">CBCHmacBox</span>.
                  </li>
                  <li>
                    افزودن <span className="font-mono text-zinc-200">save_session</span>/<span className="font-mono text-zinc-200">load_session</span>، پشتیبانی خودکار از <span className="font-mono">session_file</span>، fallback اندپوینت‌ها، <span className="font-mono">pinned_cert_sha256</span>، لوپ <span className="font-mono">start_listening()</span>، <span className="font-mono">keepalive</span>، <span className="font-mono">MessageAck (0x09)</span> و متادیتای <span className="font-mono">j41</span> اندروید.
                  </li>
                  <li>
                    رفع باگ‌های واقعیِ کشف‌شده در تست زنده: <span className="font-mono">schedule_message</span> (انکودر دقیق protobuf)، <span className="font-mono">UpdateProto (12578)</span>، <span className="font-mono">ResponseProto (63640)</span>، <span className="font-mono">check_username</span>، <span className="font-mono">get_internet_bundles</span>، <span className="font-mono">load_group_avatars</span>، <span className="font-mono">get_topics</span> و مدل‌های <span className="font-mono">Story</span> (۱۰۰ تست واحد پاس‌شده + رفع React <span className="font-mono">#130</span> در مستندات).
                  </li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.5.1</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    افزودن <span className="font-mono text-zinc-200">rate_limit</span> و{" "}
                    <span className="font-mono text-zinc-200">auto_backoff</span> به <span className="font-mono">Client</span> برای کنترل نرخ درخواست‌ها و مکث نمایی خودکار.
                  </li>
                  <li>
                    افزودن <span className="font-mono text-zinc-200">reply_naturally()</span> (چرخه استاندارد seen + typing + پاسخ) و{" "}
                    <span className="font-mono text-zinc-200">group_call_session()</span> (مدیریت تمیز ورود و خروج از تماس گروهی).
                  </li>
                  <li>
                    افزودن انتخاب ترنسپورت (<span className="font-mono">transport="web" | "android"</span>)، ثابت{" "}
                    <span className="font-mono">ANDROID_ENDPOINTS</span> و تغییر لایسنس به <span className="font-mono">MITNC-1.0</span> (۹۰ تست پاس‌شده).
                  </li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.5.0</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    افزودن رپرهای کامل <span className="font-mono text-zinc-200">Client</span> برای تماس و میت (<span className="font-mono">start_call</span>، <span className="font-mono">generate_call_link</span>، تماس گروهی و مدیریت شرکت‌کنندگان).
                  </li>
                  <li>
                    افزودن تسک‌های زمان‌بندی‌شده (<span className="font-mono">schedule_task</span>)، رسانه‌های اشتراکی، خلاصه‌سازی لینک (<span className="font-mono">get_link_summary</span>) و تبدیل ویس به متن (<span className="font-mono">get_voice_transcript</span>).
                  </li>
                  <li>
                    افزودن متدهای مجله، مخاطبین برتر، آواتار گروه، مینی‌اپ و سرویس‌های مالی/قبض (ارتقای مرجع کلاینت به ۲۲۶ متد و ۸۷ تست واحد پاس‌شده).
                  </li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.4.2</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    پشتیبانی از ارسال پیام به ربات‌ها در <span className="font-mono text-zinc-200">send_message()</span> با فال‌بک خودکار به{" "}
                    <span className="font-mono text-zinc-200">ChatType.BOT</span> (رفع Issue #4).
                  </li>
                  <li>
                    افزودن متد <span className="font-mono text-zinc-200">load_avatars()</span> برای دریافت عکس پروفایل کاربران (Issue #1).
                  </li>
                  <li>به‌روزرسانی ماتریس CI به Python 3.10–3.13 و افزودن تست‌های رگرسیون.</li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.4.1</span>
                  <span className="release-label" lang="en">Release</span>
                </div>
                <ul className="release-notes">
                  <li>
                    رفع باگ اعتبارسنجی <span className="font-mono text-zinc-200">TextMessage</span> در{" "}
                    <span className="font-mono text-zinc-200">DialogResponse</span> هنگام خالی بودن فیلد <span className="font-mono">1</span>.
                  </li>
                  <li>بازطراحی مینیمال مستندات با React، Tailwind و کامپوننت‌های shadcn همراه با مرجع ۱۳۳ متد Client و مرورگر تعاملی ۷۳۰ متد RPC.</li>
                </ul>
              </div>

              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.4.0</span>
                  <span className="release-label" lang="en">Major Update</span>
                </div>
                <ul className="release-notes">
                  <li>افزودن ۴۸ نام سرویس و ۶۴۳ متد RPC به پوشش پروتکل نسخهٔ وب بله.</li>
                  <li>به‌روزرسانی <span className="font-mono text-zinc-200">app_version</span> به <span className="font-mono">193962</span> و هماهنگ‌سازی <span className="font-mono">User-Agent</span>.</li>
                  <li>رفع نشت حافظه در <span className="font-mono">send_bytes()</span>، اصلاح هدر <span className="font-mono">upload()</span>، اصلاح <span className="font-mono">get_me()</span> و فیکس مدل‌های <span className="font-mono">Story</span>.</li>
                </ul>
              </div>
            </div>
          </section>

          <footer className="site-footer">
            <div className="footer-brand">
              <a className="wordmark" href="#overview" lang="en" onClick={(event) => onNavigate(event, "overview")}>
                <Wordmark />
              </a>
              <span>ساخته‌شده توسط محمدامین مدنی محمدی <bdi>(@aminmadani)</bdi></span>
            </div>
            <div className="footer-links" dir="ltr" lang="en">
              <a href={GITHUB_URL} target="_blank" rel="noreferrer"><GitHubIcon /> GitHub</a>
              <a href={PYPI_URL} target="_blank" rel="noreferrer"><PyPIIcon /> PyPI</a>
              <a href={BALE_URL} target="_blank" rel="noreferrer"><MessageCircle /> Bale</a>
            </div>
          </footer>
        </main>
      </div>
    </>
  );
}

export default App;
