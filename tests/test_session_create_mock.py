import os
import pathlib
import pytest
from unittest.mock import AsyncMock, patch

from aiobale import Client
from aiobale.enums import SendCodeType
from aiobale.types.responses import PhoneAuthResponse, Value


@pytest.mark.asyncio
async def test_session_file_creation_on_validate_code(tmp_path: pathlib.Path):
    """
    تست واحد: بررسی ساخت فیزیکی فایل سشن روی دیسک پس از تایید کد پیامکی
    """
    # مسیر موقت در یک پوشه فرعی که هنوز وجود ندارد
    session_file = tmp_path / "custom_sessions" / "989120000000.bale"
    assert not session_file.exists()

    # خواندن نمونه داده باینری سشن معتبر از یک سشن موجود در پروژه
    fixture_session = pathlib.Path("sessions/989302359914.bale")
    if not fixture_session.exists():
        pytest.skip("Fixture session not found")
    sample_content = fixture_session.read_bytes()

    client = Client(session_file=session_file, phone_number=989120000000)

    # شبیه‌سازی پاسخ سرور بله به متد validate_code با بایت‌های معتبر
    client.session.post = AsyncMock(return_value=sample_content)

    res = await client.validate_code(code="12345", transaction_hash="dummy_hash")

    # ۱. بررسی اینکه فایل روی دیسک ایجاد شده است
    assert session_file.exists(), "Session file was not created on disk!"
    assert session_file.stat().st_size > 0, "Session file is empty!"
    assert session_file.read_bytes() == sample_content

    # ۲. بررسی مقداردهی صحیح خصوصیات کلاینت
    assert client.id is not None
    assert client.token is not None
    assert client.me is not None
