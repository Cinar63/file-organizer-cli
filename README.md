# Basit Araç Testi — Dosya Düzenleyici CLI

Dağınık klasörlerdeki dosyaları uzantılarına göre otomatik kategorilere ayıran hafif bir Python komut satırı aracı.

## Özellikler
- Ek paket kurulumu gerektirmeden Python standart kütüphanesi ile çalışır.
- `--dry-run` parametresi ile dosyaları taşımadan önizleme yapar.
- Aynı isimde dosya varsa üzerine yazmak yerine numaralandırarak (`dosya_1.ext`) taşır.

## Kullanım

Önizleme yapmak için:
```bash
python organizer.py "C:\Kullanicilar\Ornek\Downloads" --dry-run
