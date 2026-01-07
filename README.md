# MCP Odev Servisi

Bu proje, MCP (Model Context Protocol) kullanılarak hazırlanmış bir servistir.
İçerisinde matematiksel işlem yapan bir tool ve Public API'den veri çeken bir tool bulunur.

## Kurulum

pip install -r requirements.txt


## Çalıştırma

Projeyi görsel arayüz (Inspector) ile test etmek için terminale şu komutu yapıştırın:

npx @modelcontextprotocol/inspector python odev_servisi.py


## Özellikler
1. **toplama_yap**: İki sayıyı toplar.
2. **rastgele_gercek_getir**: Requests kütüphanesi kullanarak dışarıdan (Open API) veri çeker.
