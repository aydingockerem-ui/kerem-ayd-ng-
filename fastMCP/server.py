from fastmcp import FastMCP

mcp = FastMCP("Demo MCP Server")


@mcp.tool
def topla(a: int, b: int) -> int:
    """
    İki sayıyı toplar.
    """
    return a + b


@mcp.tool
def cikar(a: int, b: int) -> int:
    """
    İki sayıyı çıkarır.
    """
    return a - b


@mcp.tool
def selamla(isim: str) -> str:
    """
    Kullanıcıyı selamlar.
    """
    return f"Merhaba {isim}, MCP dünyasına hoş geldin!"


if __name__ == "__main__":
    mcp.run()