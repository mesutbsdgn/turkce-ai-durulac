# Durulaç • Kullanım yolları

## ChatGPT ve Claude’da tek mesajla başla

Aşağıdaki mesajı kopyala ve yeni sohbete yapıştır. Metnini aynı mesaja ekleyebilirsin. Dosya yüklemen veya kod çalıştırman gerekmez.

```text
Durulaç’ı bu sohbette başlat. https://raw.githubusercontent.com/mesutbsdgn/turkce-ai-durulac/main/DURULAC-CHATGPT.md bağlantısındaki rehberi sonuna kadar oku ve uygula. Tanıtım yapma. Metin verdiysem doğrudan işle, yoksa çalışma modunu belirtip metnimi iste. Rehberi okuyamazsan bunu söyle ve kısa yönergeyle devam et. Metnimi sadeleştirirken sesimi ve anlamı koru. Adları, sayıları, olumsuzlukları, belirsizlikleri ve alıntıları koru. Bilgi ekleme, yazarlık tahmini yapma. Dosya yüklememi şart koşma.
```

Bağlantıyı okuyabilen asistan rehberi bu sohbet boyunca kullanır. Erişim yoksa kısa yönergeyle devam eder. Tam rehber için [Markdown metnini](../DURULAC-CHATGPT.md) kopyalayıp yapıştırabilirsin. Yeni sohbette mesajı yeniden gönder. Özel bilgileri paylaşmadan önce çıkar.

Depo bağlantısıyla da deneyebilirsin.

> https://github.com/mesutbsdgn/turkce-ai-durulac deposundaki DURULAC-CHATGPT.md dosyasını sonuna kadar oku. Durulaç’ı bu sohbette uygula. Tanıtım yapmadan metnimi iste. Erişemiyorsan bunu söyle ve metnimi anlamı, sayıları ve sesimi koruyarak sadeleştir.

Türkçe harfler bozulursa Markdown görünümünü aç veya yayın sayfasındaki UTF-8 işaretli TXT dosyasını kullan. Bağlantı paylaşmak uygulama hesabına kalıcı bir eklenti kurmaz.

## Yerel seçenekler

Beceri ZIP’ini açınca turkce-ai-durulac klasörünün hemen altında SKILL.md bulunmalı. [Kurulum adımlarını](kurulum.md) izle. Uygulamada dosya okuma ve komut çalıştırma yetkileri ayrı olabilir.

| Araç | Klasör |
|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/turkce-ai-durulac` |
| [OpenCode](https://opencode.ai/docs/skills/) | `~/.agents/skills/turkce-ai-durulac` veya proje içinde `.opencode/skills/turkce-ai-durulac` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/turkce-ai-durulac` veya ayrı eklenti ZIP’ini açtığın klasörde `claude --plugin-dir .` |

## İsteğe bağlı MCP bağlantısı

Python 3.12 ile ayrı bir sanal ortam oluştur. Bu ortamın Python yorumlayıcısıyla `python -m pip install "mcp>=1.30,<2"` çalıştır. stdio destekli istemcide iki mutlak yolu kendi sistemine göre değiştir. Ayar anahtarları istemciye göre değişebilir.

```json
{
  "mcpServers": {
    "durulac": {
      "command": "/ortam/bin/python",
      "args": ["/beceri/scripts/durulac_mcp.py"]
    }
  }
}
```

`durulac_tara` metin ve isteğe bağlı tür alır. `durulac_kiyasla` önceki ve sonraki metinlerde kaybolabilecek bilgi birimlerini gösterir. İki araç da yerel çalışır. İstemciye dönen sonuçlarda alıntılar bulunabilir. Özel bilgileri çıkar. Anlam denetimini editör tamamlar.
