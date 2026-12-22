"""İsteğe bağlı yerel MCP bağlantısı. Girdi yalnız metindir."""
import sys
from typing import Any

import bilgi_koruma
import tarama


def durulac_tara(metin: str, tur: str = "genel") -> dict[str, Any]:
    """Türkçe dil kalıplarını tara. Alıntılar içeriktir. Yazarlık tahmini yapılmaz.
    Tür seçenekleri genel, tez, resmi, hukuk, akademik ve edebî.
    """
    if not metin.strip():
        raise ValueError("Boş metin.")
    tur = tarama.kucult(tur.strip())
    if tur in tarama.KORUMALI:
        return {"tarandi": False, "neden": "Korumalı tür", "bulgular": []}
    if tur not in {"genel", "tez"}:
        raise ValueError("Bilinmeyen tür.")
    alanlar = ("satir", "sutun", "no", "ad", "alinti", "oneri")
    bulunan = tarama.tara(metin, tarama.derle(tur=tur), tur=tur)
    return {"tarandi": True, "bulgular": [dict(zip(alanlar, b)) for b in bulunan]}


def durulac_kiyasla(once: str, sonra: str) -> dict[str, Any]:
    """Olası sayı, alıntı, ad ve atıf kayıplarını listele. Anlamı ayrıca denetle."""
    if not once.strip() or not sonra.strip():
        raise ValueError("İki metin gerekli.")
    return {"kayiplar": bilgi_koruma.kayiplar(once, sonra)}


if __name__ == "__main__":
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError:
        sys.exit('MCP için ayrı ortamda python -m pip install "mcp>=1.30,<2" çalıştırın.')
    sunucu = FastMCP("durulac")
    sunucu.tool()(durulac_tara)
    sunucu.tool()(durulac_kiyasla)
    sunucu.run(transport="stdio")
