export interface GuideBlock {
  title: string;
  paragraphs?: string[];
  bullets?: string[];
  example?: { filename?: string; language?: "python" | "bash"; code: string };
}

export interface Guide {
  id: string;
  label: string;
  title: string;
  intro: string;
  blocks: GuideBlock[];
}

export const QUICKSTART_STEPS: GuideBlock[] = [
  {
    title: "اجرای اولین نمونه",
    paragraphs: [
      "نمونه را با نام `bot.py` ذخیره کنید. بعد از اجرا، اگر فایل نشست وجود نداشته باشد، برنامه در ترمینال اطلاعات ورود را می‌خواهد و نشست را در `sessions/echo.bale` ذخیره می‌کند. در بله `/start` را بفرستید و بعد یک متن معمولی ارسال کنید.",
      "با نصب pip، دستور `python bot.py` را با همان مفسری اجرا کنید که بسته روی آن نصب شده است. با uv در یک پروژهٔ دارای `pyproject.toml` از `uv run bot.py` استفاده کنید.",
    ],
  },
  {
    title: "اگر مرحلهٔ اول جواب نداد",
    bullets: [
      "برای تست ربات، از حساب دیگری پیام بفرستید. کلاینت بعضی پیام‌های خروجی خودش را فیلتر می‌کند.",
      "اگر ترمینال تعاملی ندارید، از فایل نشست معتبر یا توکنِ از قبل دریافت‌شده استفاده کنید. راهنمای احراز هویت هر دو روش را توضیح می‌دهد.",
      "هندلر `/start` بالاتر از هندلر عمومی متن ثبت شده است. Dispatcher نخستین هندلر منطبق را اجرا می‌کند.",
    ],
  },
];

export const GUIDES: Guide[] = [
  {
    id: "auth",
    label: "AUTHENTICATION",
    title: "احراز هویت و مدیریت نشست",
    intro: "Client ابتدا توکن صریح یا نشست ذخیره‌شده را می‌خواند. اگر هر دو غایب باشند، در یک ترمینال تعاملی ورود با شمارهٔ تلفن شروع می‌شود.",
    blocks: [
      {
        title: "ورود تعاملی و استفادهٔ مجدد از نشست",
        bullets: [
          "در نخستین اجرا `session_file` مشخص کنید و مراحل شماره، کد و در صورت درخواست، رمز دومرحله‌ای را در ترمینال بگذرانید. نشست معتبر در اجراهای بعدی از همان مسیر خوانده می‌شود.",
          "پسوند مسیر به `.bale` تبدیل می‌شود. مسیر نسبی از پوشهٔ کاری فرایند حساب می‌شود. برای چند حساب، فایل‌های جداگانه در نظر بگیرید.",
          "فایل نشست حاوی اطلاعات ورود است. آن را بیرون از Git و با دسترسی محدود نگه دارید و در گزارش خطا یا تصویر ترمینال منتشر نکنید.",
        ],
      },
      {
        title: "اجرای بدون ترمینال",
        paragraphs: [
          "برای سرور و کانتینر، یا یک نشست معتبر را در مسیر ثابتی در اختیار فرایند بگذارید یا توکن را از متغیر محیطی بخوانید. وقتی فقط از توکن استفاده می‌کنید، `session_file=None` مسیر فایل نشست را حذف می‌کند.",
          "پارامتر `proxy` به سازندهٔ نشست aiohttp منتقل می‌شود. پراکسی HTTP با نسخه‌ای از aiohttp کار می‌کند که `ClientSession(proxy=...)` را بپذیرد. برای نمونه، aiohttp 3.9.5 این آرگومان را ندارد و aiohttp 3.14.5 آن را می‌پذیرد. اتصال SOCKS به کانکتور جداگانه نیاز دارد.",
        ],
        example: { filename: "headless.py", code: String.raw`import os

from aiobale import Client, Dispatcher

if __name__ == "__main__":
    client = Client(
        Dispatcher(),
        token=os.environ["AIOBALE_TOKEN"],
        session_file=None,
        proxy=os.environ.get("AIOBALE_HTTP_PROXY"),
    )
    client.run()` },
      },
      {
        title: "بررسی و پایان نشست",
        paragraphs: [
          "دستور `aiobale info sessions/echo.bale` نشست را به‌صورت محلی بررسی می‌کند. اگر هدف فقط قطع برنامه است از `await client.stop()` استفاده کنید. `sign_out()` نشست حساب را خاتمه می‌دهد و با تنظیم پیش‌فرض فایل محلی را هم حذف می‌کند.",
        ],
      },
    ],
  },
  {
    id: "architecture",
    label: "ARCHITECTURE & LIFECYCLE",
    title: "معماری و چرخهٔ اجرا",
    intro: "در مسیر دریافت، نشست شبکه پروتکل باینری را باز می‌کند، مدل Update را به Client می‌دهد و سپس Dispatcher رویداد را به هندلر منطبق می‌رساند.",
    blocks: [
      {
        title: "مسئولیت هر لایه",
        bullets: [
          "`Client` احراز هویت، چرخهٔ اتصال، فراخوانی‌های سطح‌بالا و ساخت مدل‌های پاسخ را هماهنگ می‌کند.",
          "`AiohttpSession` اتصال WebSocket، درخواست‌های HTTP، آپلود و دانلود را بر عهده دارد. `await client(method)` با نشست WebSocket فعال از همان مسیر استفاده می‌کند و در غیر این صورت درخواست gRPC-Web می‌فرستد.",
          "`Dispatcher` ترتیب هندلرها، دادهٔ فیلترها، اجرای میدلورها و ساخت `FSMContext` را مدیریت می‌کند. `Router` برای سازمان‌دهی هندلرها در ماژول‌های مستقل است.",
        ],
      },
      {
        title: "انتخاب نقطهٔ ورود",
        bullets: [
          "`client.run()` ورودی سادهٔ اسکریپت است. داخل حلقهٔ موجود، از `await client.start()` استفاده کنید و پاک‌سازی را در `finally` انجام دهید.",
          "`start(run_in_background=True)` بعد از شروع شنونده برمی‌گردد. فرایند میزبان باید حلقه را زنده نگه دارد و در پایان `stop()` را صدا کند. این حالت حلقهٔ اتصالِ مجددِ اجرای foreground را ادامه نمی‌دهد.",
          "`lifespan=` یک context manager ناهمگام برای منابع برنامه می‌پذیرد. در مسیر start، ورود به lifespan قبل از handshake است. در اجرای background، lifespan با بازگشت start خارج می‌شود.",
          "هنگام ادغام با میزبان دیگری که سیگنال‌ها را مدیریت می‌کند، می‌توانید `signal_handling=False` بدهید و پایان برنامه را در همان میزبان هماهنگ کنید.",
        ],
        example: { filename: "lifecycle.py", code: String.raw`import asyncio

from aiobale import Client, Dispatcher

async def main():
    client = Client(Dispatcher(), session_file="sessions/service.bale")
    try:
        await client.start()
    finally:
        await client.stop()

if __name__ == "__main__":
    asyncio.run(main())` },
      },
    ],
  },
  {
    id: "routing",
    label: "ROUTING, FILTERS & MIDDLEWARE",
    title: "روترها، فیلترها و میدلورها",
    intro: "هندلرهای هر قابلیت را روی یک Router ثبت کنید و پس از تعریف هندلرها، روتر را با include_router به Dispatcher اضافه کنید.",
    blocks: [
      {
        title: "ترتیب هندلرها و تزریق داده",
        bullets: [
          "برای یک نوع رویداد فقط اولین هندلر منطبق اجرا می‌شود. مسیرهای خاص، مانند `Command(\"help\")` یا حالت‌های FSM، باید قبل از هندلر عمومی ثبت شوند.",
          "فیلترهای جداگانهٔ یک دکوراتور با AND بررسی می‌شوند. `F` برای ویژگی‌ها، `Command` برای فرمان‌ها و `IsMedia()` و `ChatTypeFilter` برای دسته‌بندی رویداد موجودند. پایهٔ فیلتر سفارشی `Filter` است.",
          "فیلتر می‌تواند دیکشنری برگرداند تا کلیدهای آن به هندلر تزریق شوند. `Command` مقدار `command` از نوع `CommandObject` می‌دهد. `client` از مسیر دریافت رویداد و `state` در رویدادهای قابل انتساب به چت و کاربر وارد می‌شود.",
        ],
        example: { filename: "routing.py", code: String.raw`from aiobale import Client, Command, CommandObject, Dispatcher, F, Router
from aiobale.types import Message

help_router = Router(name="help")

@help_router.message(Command("help"))
async def show_help(message: Message, command: CommandObject):
    topic = command.args or "عمومی"
    await message.reply(f"راهنمای {topic}")

dp = Dispatcher()
dp.include_router(help_router)

@dp.message(F.text)
async def fallback(message: Message):
    await message.answer("برای راهنما /help را بفرستید.")

if __name__ == "__main__":
    Client(dp, session_file="sessions/router.bale").run()` },
      },
      {
        title: "رویدادهای WebSocket",
        paragraphs: [
          "رویدادهای قابل مسیریابی در این نسخه `message`، `message_sent`، `message_edited`، `message_deleted`، `chat_cleared`، `chat_deleted`، `username_changed`، `about_changed`، `user_blocked`، `user_unblocked`، `group_message_pinned` و `group_pin_removed` هستند. `startup` و `callback_query` دکوراتورهای پیش‌فرض این نسخه نیستند.",
        ],
      },
      {
        title: "میدلور سراسری",
        paragraphs: [
          "میدلور را با `dp.middleware(...)` ثبت کنید. پس از تطبیق فیلترها، میدلورها دور هندلر اجرا می‌شوند. میدلور قدیمی‌تر در لایهٔ بیرونی قرار می‌گیرد و می‌تواند داده اضافه کند یا با فراخوانی نکردن هندلر، پردازش را متوقف کند.",
        ],
        example: { filename: "middleware.py", code: String.raw`from aiobale import BaseMiddleware, Dispatcher

class EventContext(BaseMiddleware):
    async def __call__(self, handler, event, data):
        return await handler(event, {**data, "event_name": type(event).__name__})

dp = Dispatcher()
dp.middleware(EventContext())` },
      },
    ],
  },
  {
    id: "fsm",
    label: "STATE & CONVERSATIONS",
    title: "ماشین وضعیت و مکالمه",
    intro: "FSM برای فرمی است که پاسخ‌هایش در چند رویداد مدیریت می‌شود. Conversation برای منتظر ماندن خطیِ یک پاسخ در کلاینتی است که از قبل آپدیت دریافت می‌کند.",
    blocks: [
      {
        title: "فرم با SQLite و فرمان لغو",
        paragraphs: [
          "Dispatcher به‌صورت پیش‌فرض از `MemoryStorage` استفاده می‌کند. برای ادامهٔ فرم بعد از راه‌اندازی مجدد، `SQLiteStorage` را با مسیری ماندگار بسازید. کلید ذخیره‌سازی زوج `(chat_id, user_id)` است و داده‌های SQLite باید قابل تبدیل به JSON باشند.",
          "در این نسخه، خواندن و نوشتنِ `SQLiteStorage.update_data()` دو عملیات جداگانه‌اند. برای رویدادهای هم‌زمان یک کاربر در یک چت، تغییرات حالت را پشت‌سرهم پردازش کنید تا داده‌ای بازنویسی نشود.",
        ],
        example: { filename: "registration.py", code: String.raw`from aiobale import Client, Command, Dispatcher, F, FSMContext, SQLiteStorage, State, StatesGroup
from aiobale.types import Message

class Registration(StatesGroup):
    name = State()
    city = State()

dp = Dispatcher(storage=SQLiteStorage("registration.db"))

@dp.message(Command("cancel"))
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("فرم لغو شد.")

@dp.message(Command("register"))
async def register(message: Message, state: FSMContext):
    await state.clear()
    await state.set_state(Registration.name)
    await message.answer("نام شما چیست؟")

@dp.message(Registration.name, F.text)
async def set_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await state.set_state(Registration.city)
    await message.answer("نام شهر را بفرستید.")

@dp.message(Registration.city, F.text)
async def set_city(message: Message, state: FSMContext):
    data = await state.update_data(city=message.text)
    await state.clear()
    await message.answer(f"{data['name']}، شهر {data['city']} ثبت شد.")

if __name__ == "__main__":
    Client(dp, session_file="sessions/form.bale").run()` },
      },
      {
        title: "مکالمهٔ خطی با مهلت پاسخ",
        paragraphs: [
          "هر Client فقط یک Conversation فعال را برای هر شناسهٔ چت نگه می‌دارد. صف بر اساس چت است و پیام را بر اساس فرستنده جدا نمی‌کند. برای فرم‌های چندکاربرهٔ گروه از FSM استفاده کنید.",
          "`get_response` با تمام شدن مهلت `asyncio.TimeoutError` می‌دهد. پیام ورودی می‌تواند جداگانه به Dispatcher هم برسد.",
        ],
        example: { filename: "conversation.py", code: String.raw`import asyncio

from aiobale import Client

async def ask_name(client: Client, chat_id: int):
    async with client.conversation(chat_id, timeout=60) as conversation:
        await conversation.send_message("نام شما چیست؟")
        try:
            response = await conversation.get_response()
        except asyncio.TimeoutError:
            await conversation.send_message("مهلت پاسخ تمام شد.")
            return None
        return response.text` },
      },
    ],
  },
  {
    id: "messaging",
    label: "MESSAGES, HISTORY & CHATS",
    title: "پیام‌ها، تاریخچه و گروه‌ها",
    intro: "برای پاسخ به رویداد ورودی، میان‌برهای Message معمولاً ساده‌ترند. برای ارسال مستقل، Client به شناسه و نوع چت نیاز دارد.",
    blocks: [
      {
        title: "ارسال، پاسخ و متن بلند",
        bullets: [
          "`message.answer(text)` یک پیام تازه در همان چت می‌فرستد و `message.reply(text)` به پیام جاری ارجاع اضافه می‌کند. `message.text` برای بعضی انواع محتوا `None` است.",
          "`client.send_message(text, chat_id, chat_type)` مقصد صریح دارد. وقتی از یک Message شروع می‌کنید، `message.chat.id` و `message.chat.type` زوج معتبر مقصد هستند.",
          "`auto_split=True` متن طولانی را به چند پیام تبدیل می‌کند و در آن حالت نتیجه لیست است. `as_file_if_too_long=True` اولویت دارد و متن طولانی را در قالب سند می‌فرستد. `max_split_length` سقف تقسیم محلی است و به‌تنهایی محدودیت سرور را تعیین نمی‌کند.",
        ],
      },
      {
        title: "پیمایش تاریخچه",
        paragraphs: [
          "`load_history()` یک صفحه برمی‌گرداند. `iter_messages()` از آخرین پیام و در جهت `BACKWARD` شروع می‌کند و شناسه‌های تکراری را رد می‌کند. برای مرور معمولی `limit` بگذارید. با `limit=None` تا پایان یا رسیدن به توقف صفحه‌بندی ادامه می‌دهد.",
        ],
        example: { filename: "history.py", code: String.raw`from aiobale import Client
from aiobale.enums import ChatType

async def recent_texts(client: Client, group_id: int):
    async for message in client.iter_messages(
        chat_id=group_id, chat_type=ChatType.GROUP, limit=30, chunk_size=10
    ):
        if message.text:
            print(message.message_id, message.text)` },
      },
      {
        title: "مسیر انتخاب متد برای چت و محتوا",
        bullets: [
          "اطلاعات گروه و اعضا را با `get_full_group` و `load_members` بگیرید. در دسترسی‌هایی مثل افزودن عضو، محدودکردن کاربر یا تغییر عنوان، سطح دسترسی حساب را در همان چت بررسی کنید.",
          "برای پوشه و مرتب‌کردن گفتگوها از `load_folders`، `create_folder`، `archive_dialogs` و `pin_dialogs` شروع کنید. برای گروه‌های موضوع‌دار `create_topic` و `get_topics` را در مرجع ببینید.",
          "برای داستان‌ها `get_stories`، `get_story` و `send_story` موجود است. برای نظرسنجی، `create_poll`، `vote_poll` و `get_poll_results` را ببینید. برخی ورودی‌های این پوشش سطح‌بالا `Any` یا `**kwargs` هستند و شکل فیلد را باید در RPC مرتبط بررسی کنید.",
        ],
      },
    ],
  },
  {
    id: "media",
    label: "FILE TRANSFERS",
    title: "ارسال و دریافت فایل",
    intro: "برای سند، عکس، ویدئو، صدا و گیف از متد اختصاصی همان نوع استفاده کنید. FileInput فرمت ورودی را برای مرحلهٔ آپلود یکسان می‌کند.",
    blocks: [
      {
        title: "ارسال یک فایل از حافظه",
        bullets: [
          "متدهای ارسال مسیر، bytes، فایل‌مانند یا `FileInput` را قبول می‌کنند. برای bytes بهتر است نام و MIME را وقتی معلوم‌اند مشخص کنید.",
          "برای گزارش پیشرفت، ابتدا `upload_file(..., progress_callback=...)` و بعد `send_document(file=details, ...)` را صدا کنید. callback بایت‌های آمادهٔ ارسال را می‌شمارد و تأیید سمت سرور در پایان آپلود انجام می‌شود.",
        ],
        example: { filename: "send_report.py", code: String.raw`from aiobale import Client
from aiobale.enums import ChatType, SendType
from aiobale.types import FileInput

async def send_report(client: Client, chat_id: int):
    data = FileInput(b"status: ok\n", name="report.txt", mime_type="text/plain")

    def progress(sent, total):
        print(f"{sent} / {total or '?'} bytes")

    details = await client.upload_file(
        data, chat_id=chat_id, chat_type=ChatType.PRIVATE,
        send_type=SendType.DOCUMENT, progress_callback=progress,
    )
    return await client.send_document(
        file=details, chat_id=chat_id, chat_type=ChatType.PRIVATE,
        caption="گزارش آماده است.",
    )` },
      },
      {
        title: "دانلود به مسیر یا حافظه",
        paragraphs: [
          "روی یک پیام رسانه‌ای `await message.download(destination=...)` را صدا کنید. برای فایل بزرگ مسیر بدهید تا تکه‌ها روی دیسک نوشته شوند. با `destination=None` نتیجه در `BytesIO` نگه داشته می‌شود. اگر فقط file ID و access hash دارید، از `client.download_file()` استفاده کنید.",
        ],
        example: { filename: "download.py", code: String.raw`from pathlib import Path

from aiobale.types import Message

async def save_document(message: Message, directory: Path):
    if not message.document:
        return None
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{message.message_id}.bin"
    await message.download(destination=target)
    return target` },
      },
    ],
  },
  {
    id: "tools",
    label: "KEYBOARDS & CLI",
    title: "کیبوردها و ابزار خط فرمان",
    intro: "سازندهٔ کیبورد خروجی ساختاریافته برای پیام می‌سازد. ابزار خط فرمان نسخهٔ ۰٫۴٫۱ پروژه ایجاد می‌کند و اطلاعات فایل نشست را نمایش می‌دهد.",
    blocks: [
      {
        title: "ساخت کیبورد inline",
        paragraphs: [
          "با `InlineKeyboardBuilder` دکمهٔ URL، کپی متن یا دادهٔ callback بسازید و خروجی `as_markup()` را به `reply_markup` بدهید. برای جدول چندصفحه‌ای، `KeyboardPaginator.get_page()` خروجی همان قالب را تولید می‌کند.",
          "برای دادهٔ callback تایپ‌شده، خروجی `CallbackData.pack()` را به دکمه بدهید. جداکننده نباید در مقدار رشته‌ها باشد. وجود سازندهٔ callback به معنی وجود رویداد پیش‌فرض `callback_query` در این نسخه نیست.",
        ],
        example: { filename: "keyboard.py", code: String.raw`from aiobale import CallbackData, InlineKeyboardBuilder
from aiobale.types import Message

class PageData(CallbackData, prefix="docs"):
    page: int

async def show_menu(message: Message):
    keyboard = InlineKeyboardBuilder()
    keyboard.button(
        text="مستندات",
        url="https://aminmadaniofficial.github.io/aiobale/",
    )
    keyboard.button(text="صفحهٔ دو", callback_data=PageData(page=2).pack())
    await message.answer("منو", reply_markup=keyboard.as_markup(2))` },
      },
      {
        title: "ساخت پروژه و بررسی نشست",
        paragraphs: [
          "`startproject` اسکلت پروژه را در پوشهٔ تازه ایجاد می‌کند. `info` فایل نشست موجود را می‌خواند. برای دیدن فرمان‌های همان نسخه `aiobale --help` را اجرا کنید. ورود تلفنی با اجرای Client شروع می‌شود.",
        ],
        example: { language: "bash", code: String.raw`aiobale --version
aiobale startproject my_bot
cd my_bot
python -m pip install -r requirements.txt
python bot.py
# After creating a session, pass its actual path:
aiobale info my_bot.bale` },
      },
    ],
  },
  {
    id: "deployment",
    label: "DEPLOYMENT & WEBHOOKS",
    title: "استقرار، وب‌هوک و چند کلاینت",
    intro: "برای اجرای بلندمدت، روش دریافت رویداد، مالک حلقهٔ asyncio و محل نگهداری نشست و دادهٔ FSM را برای هر فرایند مشخص کنید.",
    blocks: [
      {
        title: "اجرای بلندمدت و چند حساب",
        bullets: [
          "برای هر حساب فایل نشست جداگانه داشته باشید و برای FSM حساب‌های مستقل، Dispatcher و storage مجزا به کار ببرید. کلید FSM شامل شناسهٔ حساب نیست.",
          "`ClientManager.run_all()` برای اجرای مستقل و `await manager.start_all()` برای حلقهٔ موجود است. هنگام پایانِ مدیریت‌شده `await manager.stop_all()` را فراخوانی کنید.",
          "نشست فایل‌محور و SQLite را روی فضای ماندگار بگذارید. سقف نرخ را بر اساس کاربرد و پاسخ سرویس تنظیم کنید. `MessageThrottler` ابزار زمان‌بندی و retry است و تحویل دقیقاً یک‌باره را تضمین نمی‌کند.",
        ],
        example: { filename: "multi_client.py", code: String.raw`from aiobale import Client, ClientManager, Dispatcher

if __name__ == "__main__":
    manager = ClientManager()
    manager.add_client(Client(Dispatcher(), session_file="sessions/first.bale"))
    manager.add_client(Client(Dispatcher(), session_file="sessions/second.bale"))
    manager.run_all()` },
      },
      {
        title: "وب‌هوک JSON",
        paragraphs: [
          "`AiohttpWebhookServer` روی مسیر انتخابی JSON می‌پذیرد و آن را به رویداد خام `update` می‌دهد. برای آن از `@dp.register(\"update\")` استفاده کنید. این مسیر خودش وب‌هوک را در سمت ارائه‌دهنده ثبت نمی‌کند و مدل `Message` را از JSON نمی‌سازد.",
          "وقتی `secret_token` تنظیم شود، سرور هدر `X-Bale-Bot-Api-Secret-Token` را بررسی می‌کند. `GET /health` زنده بودن سرویس HTTP را نشان می‌دهد. پاسخ موفق POST پیش از پردازش هندلر فرستاده می‌شود و رسیدِ پردازش نهایی نیست.",
        ],
        example: { filename: "webhook.py", code: String.raw`import os

from aiobale import AiohttpWebhookServer, Client, Dispatcher

dp = Dispatcher()

@dp.register("update")
async def on_update(payload):
    if isinstance(payload, dict):
        print("Update received:", payload.get("update_id"))

if __name__ == "__main__":
    webhook = AiohttpWebhookServer(
        client=Client(dp, session_file=None),
        secret_token=os.environ["AIOBALE_WEBHOOK_SECRET"],
    )
    webhook.run(host="127.0.0.1", port=8080)` },
      },
    ],
  },
  {
    id: "troubleshooting",
    label: "TROUBLESHOOTING & TESTING",
    title: "عیب‌یابی و تست",
    intro: "با یک نمونهٔ کوچک مسئله را جدا کنید. نسخه، نوع اجرا، نوع چت و نام متد را ثبت کنید و اطلاعات ورود را از گزارش حذف کنید.",
    blocks: [
      {
        title: "نشانه و مسیر بررسی",
        bullets: [
          "`ModuleNotFoundError`: نام نصب `aiobale-py` است و نام ماژول `aiobale`. نصب و اجرا باید با همان مفسر انجام شوند.",
          "خطای احراز هویت در محیط headless: نشست خوانا و معتبر یا token صریح لازم است. ابتدا مسیر و پوشهٔ کاری فرایند را بررسی کنید.",
          "رسیدن پیام بدون اجرای هندلر: نوع رویداد، ثبت Router، ترتیب هندلرها و فیلترها را بررسی کنید. `show_update_errors=True` به تشخیص خطای اعتبارسنجی Update در نشست پیش‌فرض کمک می‌کند.",
          "`BaleError` پاسخ خطای سرویس است و `topic` و `message` دارد. در صورت نیاز آن را پیش از `AiobaleError` بگیرید. timeout و خطاهای شبکه می‌توانند به‌صورت استثناهای جداگانه برسند.",
          "اگر درخواست ارسال timeout شد، نتیجه را نامعلوم در نظر بگیرید. قبل از ارسال دوباره، وضعیت درخواست قبلی را تا حد ممکن بررسی کنید.",
        ],
      },
      {
        title: "تست هندلر بدون شبکه",
        paragraphs: [
          "برای تست منطق مسیریابی، رویداد را مستقیم به Dispatcher بدهید. برای تست کدی که Client را صدا می‌زند، وابستگی شبکه را با fake یا AsyncMock جایگزین کنید.",
        ],
        example: { filename: "test_routing.py", code: String.raw`import pytest

from aiobale import Command, CommandObject, Dispatcher

@pytest.mark.asyncio
async def test_help_command():
    dp = Dispatcher()

    @dp.message(Command("help"))
    async def help_handler(message: str, command: CommandObject):
        return command.args

    assert await dp.dispatch("message", "/help files") == "files"` },
      },
    ],
  },
  {
    id: "android-transport",
    label: "ANDROID MTPROTO",
    title: "ترنسپورت نیتیو اندروید (Actor MTProto TCP+TLS)",
    intro: "با `transport=\"android\"`، کلاینت به‌جای WebSocket/gRPC-Web وب مستقیم روی TCP+TLS به سرور اندروید بله (`rpc-ssl-c002.bale.ai:443`) وصل می‌شود.",
    blocks: [
      {
        title: "ویژگی‌ها و استفاده سریع",
        bullets: [
          "تبادل کلید DH با `bale_prf`، رمزنگاری `CBCHmacBox` و متادیتای `j41` اندروید به‌صورت خودکار انجام می‌شود.",
          "Fallback خودکار بین اندپوینت‌های `rpc-ssl-c002`، `rpc-ssl-c001`، `rpc-ssl` و `ep.bale.ai` و پشتیبانی از `pinned_cert_sha256`.",
          "ذخیره و بازیابی خودکار فایل نشست با `session_file` (`save_session` / `load_session`).",
          "لوپ پس‌زمینه `start_listening()`، `keepalive`، `MessageAck (0x09)` و انتخاب خودکار `app_id=1` در `start_phone_auth`.",
        ],
        example: { filename: "android_bot.py", code: String.raw`import asyncio
from aiobale import Client

async def main():
    client = Client(
        transport="android",
        session_file="android_session.json",
    )
    await client.start()

asyncio.run(main())` },
      },
    ],
  },
];

export const RPC_EXAMPLE = `from aiobale import Client
from aiobale.methods import GetParameters

async def read_parameters(client: Client):
    response = await client(GetParameters())
    return response`;
