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


async def test_get_pkcs11_ids(connection: OpenVPNConnection):
    ids = await connection.pkcs11_tokens()

    assert len(ids) == 1
