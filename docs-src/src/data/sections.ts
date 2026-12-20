type DocGroup = "start" | "guides" | "reference";

export interface DocSection {
  id: string;
  title: string;
  group: DocGroup;
  badge?: string;
  keywords?: string;
}

export const DOC_SECTIONS: DocSection[] = [
  { id: "overview", title: "معرفی", group: "start", badge: "v0.5.1", keywords: "aiobale overview" },
  { id: "quickstart", title: "نصب و ساخت اولین ربات", group: "start", keywords: "quickstart install pip uv echo bot شروع سریع" },
  { id: "auth", title: "احراز هویت و مدیریت نشست", group: "start", keywords: "auth login session token proxy docker headless .bale ورود توکن پراکسی" },
  { id: "architecture", title: "معماری و چرخهٔ اجرا", group: "guides", keywords: "architecture lifecycle websocket grpc start stop lifespan session" },
  { id: "routing", title: "روترها، فیلترها و میدلورها", group: "guides", keywords: "routing dispatcher command events middleware di تزریق وابستگی رویداد" },
  { id: "fsm", title: "ماشین وضعیت و مکالمه", group: "guides", keywords: "fsm state sqlite memorystorage conversation حافظه فرم timeout" },
  { id: "messaging", title: "پیام‌ها، تاریخچه و گروه‌ها", group: "guides", keywords: "message reply iter_messages history group channel topics folders poll" },
  { id: "media", title: "ارسال و دریافت فایل", group: "guides", keywords: "upload_file download_file media FileInput send_document عکس رسانه پیشرفت" },
  { id: "tools", title: "کیبوردها و ابزار خط فرمان", group: "guides", keywords: "keyboard callback paginator cli startproject info" },
  { id: "deployment", title: "استقرار، وب‌هوک و چند کلاینت", group: "guides", keywords: "deployment webhook ClientManager docker server health secret" },
  { id: "troubleshooting", title: "عیب‌یابی و تست", group: "guides", keywords: "troubleshooting test pytest debug timeout BaleError AiobaleError خطا" },
  { id: "android-transport", title: "ترنسپورت نیتیو اندروید", group: "guides", keywords: "android mtproto actor tcp tls pinned_cert_sha256 save_session اندروید" },
  { id: "client-methods", title: "مرجع متدهای Client", group: "reference", badge: "134", keywords: "Client API typed signature method" },
  { id: "rpc-explorer", title: "مرجع سرویس‌های RPC", group: "reference", badge: "730", keywords: "RPC protobuf schema service raw methods aliases" },
  { id: "changelog", title: "تغییرات نسخه‌ها", group: "reference", keywords: "release changelog changes" },
];

export const CODE_INSTALL_PIP = "python -m pip install -U aiobale-py";
export const CODE_INSTALL_UV = "uv add aiobale-py";

export const CODE_QUICKSTART = `from aiobale import Client, Command, Dispatcher, F
from aiobale.types import Message

dp = Dispatcher()

@dp.message(Command("start"))
async def on_start(message: Message):
    await message.reply("سلام! یک پیام متنی بفرستید.")

@dp.message(F.text)
async def on_text(message: Message):
    await message.answer(f"دریافت شد: {message.text}")

if __name__ == "__main__":
    Client(dp, session_file="sessions/echo.bale").run()`;
