import pytest
from unittest.mock import MagicMock
import asyncio
from openvpn_gui.openvpn import omi


pytestmark = pytest.mark.anyio


@pytest.fixture
async def protocol() -> omi.OmiProtocol:
    future: asyncio.Future[bool] = asyncio.Future()
    transport = MagicMock()

    protocol = omi.OmiProtocol(future, omi.ConnectionProperties(""))
    protocol.connection_made(transport)
    return protocol


async def test_pkcs11_id_count_old_format(protocol: omi.OmiProtocol):
    result = protocol.queue_command("pkcs11-id-count")

    response = "PKCS11ID-COUNT:1"
    protocol.data_received(f">{response}\r\n".encode())

    await result
    assert result.result().status_text == "1"


async def test_pkcs11_id_get_old_format(protocol: omi.OmiProtocol):
    result = protocol.queue_command("pkcs11-id-get 0")

    response = "PKCS11ID-ENTRY:'0', ID:'...', BLOB:'Hello there!'"
    protocol.data_received(f">{response}\r\n".encode())

    await result
    assert result.result().status_text == "'0', ID:'...', BLOB:'Hello there!'"


async def test_pkcs11_id_count_new_format(protocol: omi.OmiProtocol):
    protocol.recv_notify_INFO("OpenVPN Management Interface Version (7)")

    result = protocol.queue_command("pkcs11-id-get 0")

    protocol.data_received("0\r\nEND\r\n".encode())

    await result
    assert result.result().result[0] == "0"


async def test_pkcs11_id_get_new_format(protocol: omi.OmiProtocol):
    protocol.recv_notify_INFO("OpenVPN Management Interface Version (7)")

    response = ["0,some_id,some_blob", "END", ""]
    result = protocol.queue_command("pkcs11-id-get 0")

    protocol.data_received("\r\n".join(response).encode())

    await result
    assert result.result().result[0] == response[0]
