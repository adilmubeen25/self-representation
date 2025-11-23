import socket
from collections.abc import AsyncGenerator
from contextlib import closing
from typing import cast

import pytest
import pytest_asyncio
from pm_env.mcp_servers.http_mcp_server import HttpMcpServer, run_server
from pm_env.schemas.http_mcp_server_config import HttpMcpServerConfig
from pm_env.schemas.transcript import Transcript
from pm_env.tools.bash import bash


def find_free_port() -> int:
    """Find a free port on localhost."""
    with closing(socket.socket(socket.AF_INET, socket.SOCK_STREAM)) as s:
        s.bind(("", 0))
        s.listen(1)
        port = cast(int, s.getsockname()[1])
    return port


@pytest_asyncio.fixture(scope="function")
async def mcp_server() -> AsyncGenerator[HttpMcpServer]:
    free_port = find_free_port()
    config = HttpMcpServerConfig(host="0.0.0.0", port=free_port)
    dummy_task_id = ""

    with run_server(config, dummy_task_id) as server:
        yield server


@pytest_asyncio.fixture
async def bash_tool():
    tool = bash()
    try:
        yield tool
    finally:
        await tool.dispose()


@pytest.fixture
def transcript() -> Transcript:
    return Transcript(run_id="run_id")
