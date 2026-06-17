# MCP Demo Projesi

Bu proje, Model Context Protocol (MCP) mimarisini kullanarak basit bir MCP Server ve MCP Client uygulaması geliştirmek amacıyla hazırlanmıştır.

## Kullanılan Teknolojiler

* Python 3.10+
* FastMCP
* MCP (Model Context Protocol)

## Proje Yapısı

```text
project/
│
├── requirements.txt
├── server.py
├── client.py
└── README.md
```

## requirements.txt

```txt
fastmcp<3
```

## Server (server.py)

Sunucu tarafında üç adet araç (tool) tanımlanmıştır:

* topla(a, b)
* cikar(a, b)
* selamla(isim)

Server kodu:

```python
from fastmcp import FastMCP

mcp = FastMCP("Demo MCP Server")


@mcp.tool
def topla(a: int, b: int) -> int:
    return a + b


@mcp.tool
def cikar(a: int, b: int) -> int:
    return a - b


@mcp.tool
def selamla(isim: str) -> str:
    return f"Merhaba {isim}, MCP dünyasına hoş geldin!"


if __name__ == "__main__":
    mcp.run()
```

## Client (client.py)

Client uygulaması MCP Server'a bağlanır ve tanımlı araçları çağırır.

```python
import asyncio
from fastmcp import Client


async def main():
    client = Client("server.py")

    async with client:
        tools = await client.list_tools()

        print("Tool Listesi:")
        for tool in tools:
            print(tool.name)

        sonuc = await client.call_tool(
            "topla",
            {
                "a": 10,
                "b": 20
            }
        )

        print("Toplama Sonucu:", sonuc)


if __name__ == "__main__":
    asyncio.run(main())
```

## Kurulum

Projeyi çalıştırmadan önce gerekli paketleri yükleyiniz.

```bash
pip install -r requirements.txt
```

## Çalıştırma

### Server Başlatma

```bash
python server.py
```

veya

```bash
fastmcp run server.py
```

### Client Çalıştırma

```bash
python client.py
```

## Beklenen Çıktı

```text
Sunucuya bağlanıldı

Mevcut Tool'lar:
- topla
- cikar
- selamla

Toplama Sonucu:
30

Çıkarma Sonucu:
35

Selamlama Sonucu:
Merhaba Kerem, MCP dünyasına hoş geldin!
```

## Sonuç

Bu proje ile FastMCP kullanılarak temel bir MCP Server ve MCP Client uygulaması geliştirilmiştir. Server tarafında araçlar tanımlanmış, Client tarafında ise bu araçlar uzaktan çağrılarak sonuçlar alınmıştır. Böylece MCP mimarisinin temel çalışma mantığı uygulamalı olarak gösterilmiştir.
