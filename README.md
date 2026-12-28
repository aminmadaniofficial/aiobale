<p align="center">
  <img src="docs/aiobale-readme-banner-v2.png" alt="aiobale — Async Python Framework for Bale Messenger" width="70%" />
</p>

<div align="center">

[![CI Test Suite](https://github.com/aminmadaniofficial/aiobale/actions/workflows/ci.yml/badge.svg)](https://github.com/aminmadaniofficial/aiobale/actions/workflows/ci.yml)
[![PyPI Version](https://img.shields.io/pypi/v/aiobale-py.svg?color=38bdf8)](https://pypi.org/project/aiobale-py/)
[![Documentation](https://img.shields.io/badge/Docs-GitHub%20Pages-38bdf8?style=flat&logo=github)](https://aminmadaniofficial.github.io/aiobale/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-zinc.svg)](https://github.com/aminmadaniofficial/aiobale/blob/main/LICENSE)

**Modern, fast, fully asynchronous Python framework for Bale Messenger.**

[Documentation](https://aminmadaniofficial.github.io/aiobale/) • [PyPI](https://pypi.org/project/aiobale-py/) • [Quickstart](#quickstart) • [Features](#key-features) • [Examples](#examples) • [Bale Channel](https://ble.ir/aiobalepy)

</div>

---

## Overview

**aiobale** (`aiobale-py`) is an asynchronous Python framework built on `asyncio`, WebSockets, gRPC-Web, and Protocol Buffers for **Bale Messenger**. Inspired by modern bot frameworks such as `aiogram`, it provides a clean, type-safe architecture for building bots, userbots, automated services, and custom clients.

---

## Key Features

- **Pure Asyncio Core:** Non-blocking WebSocket and HTTP transport powered by `aiohttp` and `asyncio`.
- **Native Android Actor MTProto Transport (`transport="android"`):** Direct TCP+TLS connection to `rpc-ssl-c002.bale.ai:443` with DH key exchange, `CBCHmacBox` encryption, `j41` Android metadata, `save_session`/`load_session`, `UpdateBox`/`Container` unpacking, background listener loop, `MessageAck`, keepalive ping, and auto-reconnect.
- **Full Protocol Coverage (v0.4.2):** Indexes 62 Bale `Services`, 730 Protobuf RPC models across 54 active service namespaces, and 134 high-level `Client` helper methods, synchronized with `web.bale.ai` (`app_version: 193962`).
- **Modular Routing & Magic Filters:** Organize handlers across files with `Router`, `Dispatcher`, `F` (`magic-filter`), `Command`, `Regex`, and custom `BaseFilter` classes.
- **Persistent FSM:** Multi-step state machines with `State`, `StatesGroup`, `MemoryStorage`, and `SQLiteStorage`.
- **Interactive Conversations & Pagination:** Sequential wizard flows via `async with client.conversation(...)` and history streaming with `client.iter_messages(...)`.
- **Middlewares & Rate Limiting:** Request/event interception using `BaseMiddleware` and built-in `MessageThrottler`.
- **Bot & Channel Support:** Seamless messaging to users, bots (`ChatType.BOT` with automatic fallback), groups, supergroups, discussion groups, and channels.
- **Media, Avatars & Stories:** Streamed uploads and downloads via `FileInput`, profile photo fetching (`load_avatars`), folders, topics, polls, search, and stories.
- **Keyboards, CLI & Webhooks:** Chainable `InlineKeyboardBuilder`, typed `CallbackData`, `KeyboardPaginator`, `AiohttpWebhookServer`, and `aiobale` CLI scaffolding.
- **Pydantic v2 Type Safety:** Structured request/response models with full IDE autocompletion.

---

## Installation

```bash
# Install from PyPI (Web transport — lighter, Pydroid 3 / Termux friendly)
pip install -U aiobale-py

# Include optional native Android Actor MTProto transport (requires cryptography)
pip install -U "aiobale-py[android]"

# Or with uv
uv add aiobale-py

# Or install directly from GitHub
pip install git+https://github.com/aminmadaniofficial/aiobale.git
```

> **Pydroid 3 / Android Note:** `cryptography` is now optional (`aiobale-py[android]`), so the default install no longer requires compiling Rust/OpenSSL for `cryptography`. On older Pydroid 3 builds without prebuilt `pydantic-core` / `aiohttp` wheels, install `pydantic` and `aiohttp` via **Pip → Quick Install** first, then run `pip install aiobale-py`.

> **Note:** The PyPI distribution name is **`aiobale-py`**, while the Python import package is **`aiobale`**:
> ```python
> from aiobale import Client, Dispatcher, F, Conversation
> ```

---

## Quickstart

```python
import asyncio
from aiobale import Client, Dispatcher, F, Command
from aiobale.types import Message

dp = Dispatcher()
client = Client(dp, session_file="my_bot.bale")


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.reply("Welcome to aiobale.")


@dp.message(F.text)
async def echo_handler(message: Message):
    await message.reply(f"You said: {message.text}")


async def main():
    await client.start()


if __name__ == "__main__":
    asyncio.run(main())
```

On the first interactive run, `aiobale` prompts for your phone number and verification code, then persists the session in `my_bot.bale`. For headless or Docker environments, pass `token="..."` directly to `Client(...)`.

---

## Code Examples

### 1. Interactive Conversation Wizard

```python
from aiobale import Client, Dispatcher, F
from aiobale.types import Message

dp = Dispatcher()
client = Client(dp, session_file="wizard_bot.bale")


@dp.message(F.text == "/register")
async def register_flow(msg: Message, client: Client):
    async with client.conversation(msg.chat.id) as conv:
        await conv.send_message("Please enter your full name:")
        name_msg = await conv.get_response(timeout=60)

        await conv.send_message(f"Nice to meet you, {name_msg.text}. How old are you?")
        age_msg = await conv.get_response(timeout=60)

        await conv.send_message(f"Registration complete. Name: {name_msg.text}, Age: {age_msg.text}")


if __name__ == "__main__":
    client.run()
```

### 2. Message History Iteration (`iter_messages`)

```python
import asyncio
from aiobale import Client

client = Client(session_file="my_account.bale")


async def backup_chat_history(chat_id: int):
    async for message in client.iter_messages(chat_id=chat_id, limit=50):
        if message.text:
            print(f"[{message.date}] {message.sender_id}: {message.text}")
        elif message.document:
            print(f"[{message.date}] Attachment: {message.document.name}")


if __name__ == "__main__":
    asyncio.run(backup_chat_history(123456789))
```

### 3. Persistent FSM with SQLite Storage

```python
from aiobale import Client, Dispatcher, F
from aiobale.fsm import State, StatesGroup, FSMContext, SQLiteStorage
from aiobale.types import Message


class OrderForm(StatesGroup):
    item = State()
    address = State()


dp = Dispatcher(storage=SQLiteStorage("bot_orders.db"))
client = Client(dp, session_file="shop_bot.bale")


@dp.message(F.text == "/order")
async def start_order(msg: Message, state: FSMContext):
    await state.set_state(OrderForm.item)
    await msg.reply("What item would you like to order?")


@dp.message(OrderForm.item)
async def process_item(msg: Message, state: FSMContext):
    await state.update_data(item_name=msg.text)
    await state.set_state(OrderForm.address)
    await msg.reply("Please provide your delivery address:")


@dp.message(OrderForm.address)
async def process_address(msg: Message, state: FSMContext):
    data = await state.get_data()
    await state.clear()
    await msg.reply(f"Order confirmed. Item: {data.get('item_name')}, Address: {msg.text}")


if __name__ == "__main__":
    client.run()
```

### 4. High-Level Client & Direct RPC Calls

```python
from aiobale import Client
from aiobale.methods import GetUploadLimits

async def demo(client: Client):
    folders = await client.load_folders(include_muted_unread_peers=True)
    avatars = await client.load_avatars(user_id=123456)
    preview = await client.get_link_preview("https://github.com/aminmadaniofficial/aiobale")
    limits = await client(GetUploadLimits())
```

---

## Examples

The [`examples/`](examples/) directory contains ready-to-run scripts covering core workflows:

| Script | Description |
|---|---|
| [`examples/01_quickstart.py`](examples/01_quickstart.py) | Authentication and basic command handling |
| [`examples/02_fsm_registration.py`](examples/02_fsm_registration.py) | Multi-step registration with `SQLiteStorage` |
| [`examples/inline_keyboard.py`](examples/inline_keyboard.py) | Inline keyboard markup and callbacks |
| [`examples/send_file.py`](examples/send_file.py) | Uploading and sending documents/media |
| [`examples/download_file.py`](examples/download_file.py) | Downloading attachments from messages |
| [`examples/06_multi_clients.py`](examples/06_multi_clients.py) | Running multiple accounts concurrently with `ClientManager` |

---

## Documentation & Community

- **Interactive Documentation:** [https://aminmadaniofficial.github.io/aiobale/](https://aminmadaniofficial.github.io/aiobale/) (134 Client methods & 730 RPC models with `Ctrl+K` search)
- **PyPI Package:** [https://pypi.org/project/aiobale-py/](https://pypi.org/project/aiobale-py/)
- **Official Bale Channel:** [@aiobalepy](https://ble.ir/aiobalepy)
- **Community & Support Group:** [@aiobalepy_chat](https://ble.ir/aiobalepy_chat)

---

## Acknowledgements

- **Maintainer & Lead Developer:** Debugged, modernized, expanded, and actively maintained by **[Mohammad Amin Madani Mohammadi (@aminmadani)](https://github.com/aminmadaniofficial)**.

---

## Disclaimer & Acceptable Use

**English:**

> **Notice:** `aiobale` is an independent, open-source project and is not affiliated with, endorsed by, or officially connected to **Bale Messenger**.
>
> - **Intended Purpose:** This library is provided strictly for educational, research, personal account management (such as backing up personal chats), and legitimate client/automation development.
> - **Prohibited Use:** Any use of this library for spam, unsolicited bulk messaging, phishing, fraud, unauthorized access, scraping, disrupting Bale's infrastructure, or bypassing security controls and rate limits is strictly prohibited.
> - **User Responsibility:** End users are solely responsible for ensuring that their use of `aiobale` complies with all applicable laws (including computer crimes regulations) and Bale's Terms of Service. The authors and maintainers accept no liability for any misuse or damages resulting from the use of this software.

**فارسی (سلب مسئولیت و شرایط استفاده مجاز):**

<div dir="rtl">

> **توجه:** کتابخانه `aiobale` یک پروژه متن‌باز و مستقل است و هیچ‌گونه وابستگی، تایید یا ارتباط رسمی با **پیام‌رسان بله** ندارد.
>
> - **هدف استفاده:** این کتابخانه صرفاً برای اهداف آموزشی، تحقیقاتی، مدیریت حساب شخصی (مانند تهیه نسخه پشتیبان از پیام‌های خود) و توسعه کلاینت‌ها و ابزارهای مشروع ارائه شده است.
> - **موارد ممنوعه:** هرگونه استفاده از این کتابخانه برای ارسال اسپم و پیام‌های انبوه تبلیغاتی، فیشینگ، کلاهبرداری، مزاحمت، دسترسی غیرمجاز، اختلال در سرویس‌ها یا دور زدن محدودیت‌ها و مکانیزم‌های امنیتی اکیداً ممنوع است.
> - **مسئولیت کاربر:** مسئولیت کامل انطباق نحوه استفاده از این ابزار با قوانین جاری (از جمله قانون جرایم رایانه‌ای) و قوانین و شرایط استفاده پیام‌رسان بله بر عهده کاربر نهایی است و نویسندگان و نگهدارندگان پروژه هیچ مسئولیتی در قبال سوءاستفاده احتمالی یا خسارات ناشی از آن ندارند.

</div>

---

## License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for details.
