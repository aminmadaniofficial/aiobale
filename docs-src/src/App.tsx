import { useEffect, useMemo, useState } from "react";
import {
  BookOpen,
  Cpu,
  ExternalLink,
  GitCommitHorizontal,
  Layers,
  Menu,
  MessageSquare,
  Search,
  ShieldCheck,
  Terminal,
  Wrench,
  X,
  Zap,
} from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Dialog, DialogContent } from "@/components/ui/dialog";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { CodeBlock } from "@/components/CodeBlock";
import { RpcExplorer } from "@/components/RpcExplorer";
import { ClientMethodsExplorer } from "@/components/ClientMethodsExplorer";
import { AiobaleMark, GitHubIcon, PyPIIcon } from "@/components/BrandIcons";
import {
  CODE_AUTH_MODES,
  CODE_CLI_WEBHOOK,
  CODE_FSM,
  CODE_INSTALL_PIP,
  CODE_INSTALL_UV,
  CODE_QUICKSTART,
  CODE_ROUTING,
  CODE_TOOLS,
  DOC_SECTIONS,
} from "@/data/sections";

export function App() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [searchOpen, setSearchOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const [activeId, setActiveId] = useState("overview");

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setSearchOpen((prev) => !prev);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  const searchResults = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    if (!q) return DOC_SECTIONS;
    return DOC_SECTIONS.filter(
      (s) => s.title.toLowerCase().includes(q) || s.id.toLowerCase().includes(q)
    );
  }, [searchQuery]);

  const jumpTo = (id: string) => {
    setActiveId(id);
    setMobileMenuOpen(false);
    setSearchOpen(false);
    document.getElementById(id)?.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <div className="min-h-screen bg-[#141416] text-zinc-100">
      {/* Top Navbar */}
      <header className="sticky top-0 z-40 border-b border-white/[0.08] bg-[#141416]/90 backdrop-blur-md">
        <div className="mx-auto flex h-14 max-w-7xl items-center justify-between px-4 sm:px-6">
          <div className="flex items-center gap-3">
            <button
              onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
              aria-label="منو"
              className="inline-flex h-8 w-8 items-center justify-center rounded-md text-zinc-400 hover:bg-white/[0.06] hover:text-zinc-100 lg:hidden cursor-pointer"
            >
              {mobileMenuOpen ? <X className="h-4 w-4" /> : <Menu className="h-4 w-4" />}
            </button>

            <a href="#overview" className="flex items-center gap-2.5">
              <AiobaleMark className="h-5 w-5 text-sky-400" />
              <span className="font-mono text-base font-bold tracking-tight text-zinc-50">
                aiobale
              </span>
              <Badge className="font-mono">v0.4.1</Badge>
            </a>
          </div>

          <div className="flex items-center gap-2">
            <button
              onClick={() => setSearchOpen(true)}
              className="flex h-8 items-center gap-2 rounded-md border border-white/10 bg-[#1a1a1d] px-3 text-xs text-zinc-400 transition-colors hover:border-white/20 hover:text-zinc-200 cursor-pointer"
            >
              <Search className="h-3.5 w-3.5" />
              <span className="hidden sm:inline">جستجو در مستندات...</span>
              <kbd className="hidden rounded bg-white/[0.06] px-1.5 py-0.5 font-mono text-[10px] text-zinc-400 sm:inline">
                Ctrl+K
              </kbd>
            </button>

            <a
              href="https://pypi.org/project/aiobale-py/"
              target="_blank"
              rel="noreferrer"
              className="hidden sm:inline-flex"
            >
              <Button variant="ghost" size="sm" className="font-mono text-xs text-zinc-300">
                <PyPIIcon className="h-4 w-4 text-sky-400" />
                PyPI
              </Button>
            </a>

            <a
              href="https://github.com/aminmadaniofficial/aiobale"
              target="_blank"
              rel="noreferrer"
            >
              <Button variant="ghost" size="sm" className="font-mono text-xs text-zinc-300">
                <GitHubIcon className="h-4 w-4" />
                <span className="hidden sm:inline">GitHub</span>
              </Button>
            </a>
          </div>
        </div>
      </header>

      {/* Search Modal */}
      <Dialog open={searchOpen} onOpenChange={setSearchOpen}>
        <DialogContent className="p-0 overflow-hidden">
          <div className="flex items-center border-b border-white/[0.08] px-3.5">
            <Search className="h-4 w-4 text-zinc-500" />
            <input
              autoFocus
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="پرش سریع به بخش..."
              className="h-11 w-full bg-transparent px-3 text-sm text-zinc-100 placeholder:text-zinc-500 focus:outline-none"
            />
          </div>
          <div className="max-h-72 overflow-y-auto p-2">
            {searchResults.map((s) => (
              <button
                key={s.id}
                onClick={() => jumpTo(s.id)}
                className="flex w-full items-center justify-between rounded-md px-3 py-2 text-right text-sm text-zinc-300 hover:bg-white/[0.06] hover:text-zinc-50 cursor-pointer"
              >
                <span>{s.title}</span>
                {s.badge && (
                  <Badge variant="secondary" className="font-mono text-[11px]">
                    {s.badge}
                  </Badge>
                )}
              </button>
            ))}
          </div>
        </DialogContent>
      </Dialog>

      {/* Main Grid */}
      <div className="mx-auto grid max-w-7xl lg:grid-cols-[240px_1fr]">
        {/* Sidebar */}
        <aside
          className={`${
            mobileMenuOpen ? "block" : "hidden"
          } border-b border-white/[0.08] bg-[#141416] p-4 lg:sticky lg:top-14 lg:block lg:h-[calc(100vh-3.5rem)] lg:overflow-y-auto lg:border-b-0 lg:border-l lg:border-white/[0.08]`}
        >
          <div className="mb-3 px-2 text-[11px] font-semibold uppercase tracking-wider text-zinc-500">
            راهنمای جامع
          </div>
          <nav className="space-y-0.5">
            {DOC_SECTIONS.map((s) => (
              <button
                key={s.id}
                onClick={() => jumpTo(s.id)}
                className={`flex w-full items-center justify-between rounded-md px-2.5 py-2 text-right text-sm transition-colors cursor-pointer ${
                  activeId === s.id
                    ? "bg-sky-400/10 font-medium text-sky-400"
                    : "text-zinc-400 hover:bg-white/[0.04] hover:text-zinc-100"
                }`}
              >
                <span className="truncate">{s.title}</span>
                {s.badge && (
                  <span dir="ltr" className="font-mono text-[11px] text-zinc-500">
                    {s.badge}
                  </span>
                )}
              </button>
            ))}
          </nav>

          <div className="mt-8 border-t border-white/[0.08] pt-4">
            <div className="mb-2 px-2 text-[11px] font-semibold text-zinc-500">
              جامعه و پشتیبانی
            </div>
            <div className="space-y-1 text-xs">
              <a
                href="https://ble.ir/aiobalepy"
                target="_blank"
                rel="noreferrer"
                className="flex items-center justify-between rounded-md px-2.5 py-1.5 text-zinc-400 hover:bg-white/[0.04] hover:text-zinc-100"
              >
                <span>کانال رسمی بله</span>
                <span dir="ltr" className="font-mono text-sky-400">
                  @aiobalepy
                </span>
              </a>
              <a
                href="https://ble.ir/aiobalepy_chat"
                target="_blank"
                rel="noreferrer"
                className="flex items-center justify-between rounded-md px-2.5 py-1.5 text-zinc-400 hover:bg-white/[0.04] hover:text-zinc-100"
              >
                <span>گروه گفتگو</span>
                <span dir="ltr" className="font-mono text-zinc-400">
                  @aiobalepy_chat
                </span>
              </a>
            </div>
          </div>
        </aside>

        {/* Content */}
        <main className="min-w-0 divide-y divide-white/[0.08] px-5 py-10 sm:px-10 lg:px-14">
          {/* Overview / Hero */}
          <section id="overview" className="pb-14">
            <div dir="ltr" className="inline-flex items-center gap-2 font-mono text-xs text-sky-400">
              <span>aiobale-py v0.4.1</span>
              <span className="text-zinc-600">·</span>
              <span className="text-zinc-400">Python &gt;= 3.8</span>
              <span className="text-zinc-600">·</span>
              <span className="text-zinc-400">Protobuf / WebSocket</span>
            </div>

            <h1 className="mt-4 text-3xl font-extrabold tracking-tight text-zinc-50 sm:text-4xl">
              فریم‌ورک مدرن و ناهمزمان پایتون برای پیام‌رسان بله
            </h1>
            <p className="mt-4 max-w-3xl text-base leading-7 text-zinc-400">
              <strong className="text-zinc-100">aiobale</strong> یک کتابخانه تماماً{" "}
              <span className="font-mono text-zinc-200">Asyncio</span> با الهام از معماری{" "}
              <span className="font-mono text-zinc-200">aiogram</span> است که ارتباط مستقیم با
              پروتکل باینری بله (
              <span dir="ltr" className="font-mono text-zinc-300">
                wss://next-ws.bale.ai/ws/
              </span>{" "}
              و <span className="font-mono text-zinc-300">gRPC-Web</span>) را برای ساخت ربات‌ها و
              کلاینت‌های سریع فراهم می‌کند.
            </p>

            {/* Unboxed Typographic Metrics Strip */}
            <div className="mt-10 grid grid-cols-2 gap-6 border-y border-white/[0.08] py-6 sm:grid-cols-4">
              <div>
                <div dir="ltr" className="font-mono text-2xl font-bold text-zinc-50">
                  54 / 62
                </div>
                <div className="mt-1 text-xs text-zinc-400">سرویس‌های RPC بله</div>
              </div>
              <div>
                <div dir="ltr" className="font-mono text-2xl font-bold text-sky-400">
                  730
                </div>
                <div className="mt-1 text-xs text-zinc-400">متد RPC با فیلدهای Protobuf</div>
              </div>
              <div>
                <div dir="ltr" className="font-mono text-2xl font-bold text-zinc-50">
                  133
                </div>
                <div className="mt-1 text-xs text-zinc-400">متد سطح بالای Client</div>
              </div>
              <div>
                <div dir="ltr" className="font-mono text-2xl font-bold text-zinc-50">
                  193962
                </div>
                <div className="mt-1 text-xs text-zinc-400">app_version همگام با وب</div>
              </div>
            </div>

            {/* Unboxed Editorial Pillars */}
            <div className="mt-10 grid gap-8 sm:grid-cols-3">
              <div className="space-y-2">
                <div className="flex items-center gap-2 text-sm font-semibold text-zinc-100">
                  <Zap className="h-4 w-4 text-sky-400" />
                  <span>ارتباط مستقیم WebSocket + Protobuf</span>
                </div>
                <p className="text-xs leading-6 text-zinc-400">
                  سریال‌سازی باینری مستقیم با <span className="font-mono">Pydantic v2</span> و{" "}
                  <span className="font-mono">aiohttp</span> بدون نیاز به مرورگر یا واسط اضافی.
                </p>
              </div>
              <div className="space-y-2">
                <div className="flex items-center gap-2 text-sm font-semibold text-zinc-100">
                  <Cpu className="h-4 w-4 text-sky-400" />
                  <span>معماری Router، Filter و FSM</span>
                </div>
                <p className="text-xs leading-6 text-zinc-400">
                  مدیریت تمیز هندلرها با فیلترهای <span className="font-mono">F</span>، میدلورها و
                  ذخیره‌سازی وضعیت در حافظه یا <span className="font-mono">SQLite</span>.
                </p>
              </div>
              <div className="space-y-2">
                <div className="flex items-center gap-2 text-sm font-semibold text-zinc-100">
                  <ShieldCheck className="h-4 w-4 text-sky-400" />
                  <span>تاییدشده روی سرور زنده بله</span>
                </div>
                <p className="text-xs leading-6 text-zinc-400">
                  تست‌شده در عمل برای ارسال پیام، گروه، کانال، گروه دیدگاه، آپلود/دانلود فایل، پوشه‌ها و نظرسنجی.
                </p>
              </div>
            </div>

            {/* Clean Hairline Quote for Project History */}
            <blockquote className="mt-10 border-r-2 border-sky-400/60 pr-4 text-xs leading-6 text-zinc-400">
              <strong className="text-zinc-200">درباره پروژه:</strong> هسته اولیه این کتابخانه توسط{" "}
              <strong className="text-zinc-200">علیرضا جهانی (Enalite)</strong> شروع شد و پس از
              تغییرات پروتکل بله، توسط{" "}
              <strong className="text-zinc-100">محمدامین مدنی محمدی (@aminmadani)</strong> دیباگ،
              بازنویسی، با نسخه جدید وب بله همگام‌سازی و به ۶۲ سرویس و ۷۳۰ متد گسترش یافت.
            </blockquote>
          </section>

          {/* Quickstart & Auth */}
          <section id="quickstart" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <Terminal className="h-4 w-4" />
              <span>QUICKSTART &amp; AUTHENTICATION</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">نصب، احراز هویت و شروع سریع</h2>
            <p className="mt-2 text-sm text-zinc-400">
              پکیج را از PyPI نصب کنید. سه روش احراز هویت پشتیبانی می‌شود: ورود تعاملی با شماره تلفن و ذخیره سشن در{" "}
              <span className="font-mono text-zinc-200">.bale</span>، استفاده مستقیم از{" "}
              <span className="font-mono text-zinc-200">token=</span> در محیط‌های Docker/Headless و پشتیبانی از پراکسی HTTP/SOCKS.
            </p>

            <Tabs defaultValue="pip" className="mt-5">
              <TabsList>
                <TabsTrigger value="pip" className="font-mono">
                  pip
                </TabsTrigger>
                <TabsTrigger value="uv" className="font-mono">
                  uv
                </TabsTrigger>
              </TabsList>
              <TabsContent value="pip">
                <CodeBlock code={CODE_INSTALL_PIP} language="bash" />
              </TabsContent>
              <TabsContent value="uv">
                <CodeBlock code={CODE_INSTALL_UV} language="bash" />
              </TabsContent>
            </Tabs>

            <CodeBlock code={CODE_AUTH_MODES} filename="auth_modes.py" />
            <CodeBlock code={CODE_QUICKSTART} filename="bot.py" />
          </section>

          {/* Routing & Filters */}
          <section id="routing" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <BookOpen className="h-4 w-4" />
              <span>ROUTING, FILTERS &amp; DI</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">مسیریابی، فیلترها و تزریق وابستگی</h2>
            <p className="mt-2 text-sm text-zinc-400">
              رویدادها (<span className="font-mono text-zinc-200">message</span>،{" "}
              <span className="font-mono text-zinc-200">callback_query</span>،{" "}
              <span className="font-mono text-zinc-200">edited_message</span>،{" "}
              <span className="font-mono text-zinc-200">member_joined</span> و ...) را بین چند{" "}
              <span className="font-mono text-zinc-200">Router</span> تقسیم کنید، با{" "}
              <span className="font-mono text-zinc-200">F</span>،{" "}
              <span className="font-mono text-zinc-200">Command</span> و عملگرهای منطقی فیلتر بنویسید و یا{" "}
              <span className="font-mono text-zinc-200">BaseFilter</span> سفارشی بسازید.
            </p>
            <CodeBlock code={CODE_ROUTING} filename="handlers.py" />
          </section>

          {/* FSM & Middlewares */}
          <section id="fsm" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <Layers className="h-4 w-4" />
              <span>FSM, MIDDLEWARES &amp; CONVERSATION</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">ماشین وضعیت (FSM) و میدلورها</h2>
            <p className="mt-2 text-sm text-zinc-400">
              برای فرم‌ها و ویزاردهای چندمرحله‌ای از{" "}
              <span className="font-mono text-zinc-200">StatesGroup</span> همراه با{" "}
              <span className="font-mono text-zinc-200">MemoryStorage</span> یا{" "}
              <span className="font-mono text-zinc-200">SQLiteStorage</span> و برای لایه میانی از{" "}
              <span className="font-mono text-zinc-200">BaseMiddleware</span> استفاده کنید.
            </p>
            <CodeBlock code={CODE_FSM} filename="fsm_middleware.py" />
          </section>

          {/* Tools, Keyboards, Files, CLI */}
          <section id="tools" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <Wrench className="h-4 w-4" />
              <span>KEYBOARDS, FILES, CLI &amp; WEBHOOK</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">کیبوردها، فایل‌ها، CLI و پیمایش تاریخچه</h2>
            <p className="mt-2 text-sm text-zinc-400">
              ابزارهای آماده شامل <span className="font-mono text-zinc-200">InlineKeyboardBuilder</span>،{" "}
              <span className="font-mono text-zinc-200">CallbackData</span> تایپ‌شده،{" "}
              <span className="font-mono text-zinc-200">KeyboardPaginator</span>،{" "}
              <span className="font-mono text-zinc-200">MessageThrottler</span>،{" "}
              <span className="font-mono text-zinc-200">ClientManager</span> (اجرای همزمان چند اکانت)،{" "}
              <span className="font-mono text-zinc-200">AiohttpWebhookServer</span> و ابزار خط فرمان{" "}
              <span className="font-mono text-zinc-200">aiobale</span>.
            </p>
            <CodeBlock code={CODE_TOOLS} filename="keyboards_and_files.py" />
            <CodeBlock code={CODE_CLI_WEBHOOK} filename="cli_and_iter.py" />
          </section>

          {/* Full Client Methods Reference */}
          <section id="client-methods" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <MessageSquare className="h-4 w-4" />
              <span>CLIENT API REFERENCE (133 METHODS)</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">مرجع کامل متدهای سطح بالای Client</h2>
            <p className="mt-2 mb-6 text-sm text-zinc-400">
              لیست کامل و زنده تمام ۱۳۳ متد عمومی کلاس{" "}
              <span className="font-mono text-zinc-200">Client</span> همراه با امضای دقیق، نوع پارامترها و خروجی.
            </p>
            <ClientMethodsExplorer />
          </section>

          {/* Interactive RPC Explorer */}
          <section id="rpc-explorer" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <Wrench className="h-4 w-4" />
              <span>INTERACTIVE RPC REFERENCE (730 METHODS)</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">مرورگر کامل ۶۲ سرویس و ۷۳۰ متد RPC</h2>
            <p className="mt-2 mb-6 text-sm text-zinc-400">
              هر کدام از ۷۳۰ متد Protobuf را با نام کلاس، نوع بازگشتی، شماره فیلد (
              <span className="font-mono">#1</span>، <span className="font-mono">#2</span>)، نوع داده پایتون و مثال فراخوانی مستقیم بررسی کنید.
            </p>
            <RpcExplorer />
          </section>

          {/* Unboxed Timeline Changelog */}
          <section id="changelog" className="py-12">
            <div className="flex items-center gap-2 text-xs font-mono text-sky-400">
              <GitCommitHorizontal className="h-4 w-4" />
              <span>CHANGELOG</span>
            </div>
            <h2 className="mt-2 text-2xl font-bold text-zinc-50">تغییرات نسخه جدید</h2>
            <div className="mt-6 space-y-8 border-r border-white/10 pr-6">
              <div>
                <div className="flex items-center gap-3">
                  <span className="font-mono text-sm font-bold text-zinc-100">v0.4.1</span>
                  <Badge>Latest</Badge>
                </div>
                <ul className="mt-3 list-disc space-y-1.5 pr-5 text-sm text-zinc-400">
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
                  <Badge variant="secondary" className="font-mono">Major Update</Badge>
                </div>
                <ul className="mt-3 list-disc space-y-1.5 pr-5 text-sm text-zinc-400">
                  <li>افزودن ۴۸ سرویس جدید (پوشش کامل ۶۲ سرویس نسخه وب بله) و ۶۴۳ متد RPC جدید.</li>
                  <li>به‌روزرسانی <span className="font-mono text-zinc-200">app_version</span> به <span className="font-mono">193962</span> و هماهنگ‌سازی <span className="font-mono">User-Agent</span>.</li>
                  <li>رفع نشت حافظه در <span className="font-mono">send_bytes()</span>، اصلاح هدر <span className="font-mono">upload()</span>، اصلاح <span className="font-mono">get_me()</span> و فیکس مدل‌های <span className="font-mono">Story</span>.</li>
                </ul>
              </div>
            </div>
          </section>

          {/* Footer */}
          <footer className="flex flex-col items-center justify-between gap-4 pt-8 text-xs text-zinc-500 sm:flex-row">
            <span>ساخته‌شده توسط محمدامین مدنی محمدی (@aminmadani)</span>
            <div dir="ltr" className="flex items-center gap-5 font-mono">
              <a
                href="https://github.com/aminmadaniofficial/aiobale"
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1.5 hover:text-zinc-200"
              >
                <GitHubIcon className="h-3.5 w-3.5" />
                GitHub
                <ExternalLink className="h-3 w-3 opacity-60" />
              </a>
              <a
                href="https://pypi.org/project/aiobale-py/"
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1.5 hover:text-zinc-200"
              >
                <PyPIIcon className="h-3.5 w-3.5" />
                PyPI
                <ExternalLink className="h-3 w-3 opacity-60" />
              </a>
              <a
                href="https://ble.ir/aiobalepy"
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-1 text-sky-400 hover:underline"
              >
                @aiobalepy
                <ExternalLink className="h-3 w-3 opacity-60" />
              </a>
            </div>
          </footer>
        </main>
      </div>
    </div>
  );
}

export default App;
