import asyncio
from fastmcp import Client


async def main():
    # server.py dosyasını MCP Server olarak çalıştırır
    client = Client("server.py")

    async with client:
        print("Sunucuya bağlanıldı")

        tools = await client.list_tools()
        print("\nMevcut Tool'lar:")
        for tool in tools:
            print("-", tool.name)

        sonuc1 = await client.call_tool(
            "topla",
            {
                "a": 10,
                "b": 20
            }
        )

        print("\nToplama Sonucu:")
        print(sonuc1)

        sonuc2 = await client.call_tool(
            "cikar",
            {
                "a": 50,
                "b": 15
            }
        )

        print("\nÇıkarma Sonucu:")
        print(sonuc2)

        sonuc3 = await client.call_tool(
            "selamla",
            {
                "isim": "Kerem"
            }
        )

        print("\nSelamlama Sonucu:")
        print(sonuc3)


if __name__ == "__main__":
    asyncio.run(main())