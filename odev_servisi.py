from mcp.server.fastmcp import FastMCP
import requests

# 1. Servisimizi isimlendiriyoruz
mcp = FastMCP("OdevServisim")

# ---------------------------------------------------------
# GÖREV 1: Basit bir "tool" fonksiyonu (Toplama İşlemi)
# ---------------------------------------------------------
@mcp.tool()
def toplama_yap(sayi1: int, sayi2: int) -> int:
    """
    İki sayıyı toplar ve sonucu döner.
    """
    return sayi1 + sayi2

# ---------------------------------------------------------
# GÖREV 2: Public API'den veri çeken fonksiyon (Requests kullanımı)
# ---------------------------------------------------------
@mcp.tool()
def rastgele_gercek_getir() -> str:
    """
    Public bir API'den (uselessfacts) rastgele, gereksiz bir bilgi çeker.
    Python 'requests' kütüphanesi burada kullanılmaktadır.
    """
    url = "https://uselessfacts.jsph.pl/api/v2/facts/random"
    
    try:
        # Dış dünyaya istek atıyoruz (GET request)
        response = requests.get(url)
        
        # Gelen cevabı JSON formatına çeviriyoruz
        data = response.json()
        
        # Sadece metin kısmını alıp geri döndürüyoruz
        return f"Günün ilginç bilgisi: {data['text']}"
    
    except Exception as e:
        return f"API hatası oluştu: {str(e)}"

# Eğer bu dosya direkt çalıştırılırsa sunucuyu başlat
if __name__ == "__main__":
    mcp.run()
