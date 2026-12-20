"""Example: Using aiobale's native Android Actor MTProto TCP+TLS transport."""

import asyncio
from pathlib import Path

from aiobale import Client
from aiobale.client.session import ActorTcpSession

SESSION_FILE = Path("android_session.json")


async def main() -> None:
    if SESSION_FILE.exists():
        session = ActorTcpSession.load_session(SESSION_FILE, timeout=12.0)
    else:
        session = ActorTcpSession(
            timeout=12.0,
            app_version=193962,
            sdk_version=34,
            os_type="Android",
            os_version="14",
        )

    client = Client(transport="android", session=session)
    server_sid, first_mid = await session.ensure_encrypted_session()
    print(f"Connected: server_session_id={server_sid}, first_msg_id={first_mid}")

    session.save_session(SESSION_FILE)
    session.set_update_callback(lambda raw: print(f"UpdateBox received ({len(raw)} bytes)"))
    session.start_keepalive(interval=20.0)
    session.start_listening()

    # On first login, client.start_phone_auth defaults to app_id=1 and Android device_title.
    # resp = await client.start_phone_auth(989xxxxxxxxx)
    pong = await session.ping()
    print(f"Ping -> Pong OK: {pong.hex()}")

    await session.close()


if __name__ == "__main__":
    asyncio.run(main())
