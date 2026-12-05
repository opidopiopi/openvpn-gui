import pytest
from unittest.mock import Mock, MagicMock
import asyncio
from openvpn_gui.openvpn.management import OpenVPNConnection
from openvpn_gui.openvpn.client import VPNClient


pytestmark = pytest.mark.anyio


@pytest.fixture
async def connection() -> OpenVPNConnection:
    connection = OpenVPNConnection()
    await connection.connect_to_mock()

    return connection


async def test_get_pkcs11_ids_old_format(connection: OpenVPNConnection):
    await connection.send_command("version 6")
    ids = await connection.pkcs11_tokens()

    assert len(ids) == 1


async def test_get_pkcs11_ids_new_format(connection: OpenVPNConnection):
    await connection.send_command("version 7")
    ids = await connection.pkcs11_tokens()

    assert len(ids) == 1
