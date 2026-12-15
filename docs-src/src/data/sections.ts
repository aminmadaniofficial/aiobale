export interface DocSection {
  id: string;
  title: string;
  badge?: string;
}

export const DOC_SECTIONS: DocSection[] = [
  { id: "overview", title: "معرفی و معماری", badge: "v0.4.1" },
  { id: "quickstart", title: "نصب، احراز هویت و شروع سریع" },
  { id: "routing", title: "روترها، فیلترها و DI" },
  { id: "fsm", title: "FSM، میدلور و Conversation" },
  { id: "tools", title: "کیبورد، فایل، CLI و وب‌هوک" },
  { id: "client-methods", title: "مرجع کامل متدهای Client", badge: "133" },
  { id: "rpc-explorer", title: "مرورگر ۶۲ سرویس RPC", badge: "730" },
  { id: "changelog", title: "تغییرات نسخه جدید" },
];

export const CODE_INSTALL_PIP = `pip install -U aiobale-py`;
export const CODE_INSTALL_UV = `uv add aiobale-py`;

export const CODE_AUTH_MODES = `import asyncio
from aiobale import Client, Dispatcher
from aiobale.client.session import AiohttpSession

dp = Dispatcher()

# ۱) ورود تعاملی با شماره تلفن و ذخیره سشن در فایل .bale
client = Client(dp, session_file="sessions/bot.bale")

# ۲) ورود مستقیم با توکن در محیط‌های Headless / Docker
client_headless = Client(dp, token="YOUR_ACCESS_TOKEN")

# ۳) استفاده همراه با پراکسی (HTTP/SOCKS)
session = AiohttpSession(proxy="http://127.0.0.1:7897")
client_proxied = Client(dp, session=session, session_file="sessions/bot.bale")`;

export const CODE_QUICKSTART = `import asyncio
from aiobale import Client, Dispatcher, F, Command
from aiobale.types import Message

dp = Dispatcher()

@dp.startup()
async def on_startup(client: Client):
    me = await client.get_me()
    print(f"Started as {me.name} (@{me.username})")

@dp.message(Command("start"))
async def on_start(msg: Message):
    await msg.reply("سلام! ربات با aiobale v0.4.1 آماده است.")

@dp.message(F.text)
async def on_echo(msg: Message):
    await msg.reply(f"دریافت شد: {msg.text}")

async def main():
    client = Client(dp, session_file="sessions/bot.bale")
    await client.start()

if __name__ == "__main__":
    asyncio.run(main())`;

export const CODE_ROUTING = `from aiobale import Router, F, Command, CommandObject
from aiobale.enums import ChatType
from aiobale.filters import BaseFilter
from aiobale.types import Message, CallbackQuery

router = Router()

# فیلتر سفارشی (Custom Filter)
class IsAdmin(BaseFilter):
    def __init__(self, admin_ids: set[int]):
        self.admin_ids = admin_ids

    async def __call__(self, msg: Message) -> bool:
        return msg.sender_id in self.admin_ids

@router.message(Command("ban"), IsAdmin({2091967932}))
async def cmd_ban(msg: Message, command: CommandObject):
    await msg.reply(f"بررسی کاربر: {command.args}")

# ترکیب منطقی فیلترها (&, |, ~)
@router.message((F.photo | F.document) & ~F.text.contains("test"))
async def on_media(msg: Message):
    await msg.reply("فایل شما دریافت شد.")

@router.callback_query(F.data.startswith("page:"))
async def on_page(cb: CallbackQuery):
    await cb.answer("صفحه تغییر کرد")`;

export const CODE_FSM = `from aiobale import Dispatcher, F, Command, BaseMiddleware
from aiobale.fsm import State, StatesGroup, FSMContext
from aiobale.fsm.storage import SQLiteStorage
from aiobale.client.conversation import Conversation
from aiobale.types import Message

class RegisterForm(StatesGroup):
    name = State()
    age = State()

class LoggingMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        print(f"Incoming update: {type(event).__name__}")
        return await handler(event, data)

dp = Dispatcher(storage=SQLiteStorage("fsm_state.db"))
dp.message.middleware(LoggingMiddleware())

@dp.message(Command("register"))
async def start_form(msg: Message, state: FSMContext):
    await state.set_state(RegisterForm.name)
    await msg.reply("نام خود را وارد کنید:")

@dp.message(RegisterForm.name, F.text)
async def process_name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await state.set_state(RegisterForm.age)
    await msg.reply("سن خود را وارد کنید:")

@dp.message(RegisterForm.age, F.text)
async def process_age(msg: Message, state: FSMContext):
    data = await state.get_data()
    await state.clear()
    await msg.reply(f"ثبت شد: {data['name']} ({msg.text} ساله)")`;

export const CODE_TOOLS = `from aiobale import Client, ClientManager
from aiobale.enums import ChatType, SendType
from aiobale.types import FileInput
from aiobale.utils import InlineKeyboardBuilder, CallbackData, KeyboardPaginator, create_progress_bar

class ProductCB(CallbackData, prefix="prod"):
    id: int
    action: str

kb = InlineKeyboardBuilder()
kb.button(text="خرید محصول", callback_data=ProductCB(id=42, action="buy"))
kb.button(text="مستندات", url="https://aminmadaniofficial.github.io/aiobale/")
kb.adjust(2)

# آپلود فایل با نوار پیشرفت
async def upload_demo(client: Client, chat_id: int):
    def on_progress(sent: int, total: int):
        print(create_progress_bar(sent, total))

    f = FileInput(b"hello bale", name="hello.txt")
    await client.send_document(
        chat_id=chat_id,
        file=f,
        chat_type=ChatType.GROUP,
        caption="فایل با موفقیت آپلود شد",
    )`;

export const CODE_CLI_WEBHOOK = `# ساخت پروژه استاندارد با CLI
aiobale startproject my_bale_bot

# پیمایش تاریخچه پیام‌های یک چت
async for msg in client.iter_messages(chat_id=123456, chat_type=ChatType.GROUP, limit=50):
    print(msg.sender_id, msg.text)`;
