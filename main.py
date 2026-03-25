"""Entry point for the Ledger MCP server."""

from ledger.mcp.server import mcp


import utils.transport
import utils.session
def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
