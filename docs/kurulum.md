# Durulaç kurulumu

Sohbet ekranı kullanıyorsan [başlatma mesajını](../BASLAT.txt) yapıştırman yeterli. [Diğer seçeneklere](uyumluluk.md) bakabilirsin.

## Codex’e gönderebileceğin mesaj

> https://github.com/mesutbsdgn/turkce-ai-durulac deposundan Durulaç becerisini kur. Mevcut kurulumu ve yerel değişiklikleri koru. İlk kurulumda skill-installer ile --repo mesutbsdgn/turkce-ai-durulac --path . --name turkce-ai-durulac kullan. Kurulu klasörde scripts/kurulum_doktoru.py çalıştır ve sonucu bildir.

## Git ile kurulum

Tek bir yol seç. Git ve Python 3.9 veya üstü gerekir. Aşağıdaki örnekler Codex ve OpenCode için ortak dizini kullanır. Claude Code için .agents yerine .claude kullan.

### macOS ve Linux

```bash
D="$HOME/.agents/skills/turkce-ai-durulac"
git clone https://github.com/mesutbsdgn/turkce-ai-durulac.git "$D"
python3 -B "$D/scripts/kurulum_doktoru.py"
```

### Windows PowerShell

```powershell
$D = Join-Path $HOME ".agents/skills/turkce-ai-durulac"
git clone https://github.com/mesutbsdgn/turkce-ai-durulac.git $D
py -3 -B "$D/scripts/kurulum_doktoru.py"
```

`temel_hazir` true ise örnek tarama ve bilgi koruma çalıştı. Yeni oturum açıp beceri listesini kontrol et. “Durulaç ile şu metni temizle” yazıp örnek bir cümle ekle.

## Güncelleme ve kaldırma

Yukarıdaki D değişkenini kendi kurulum yoluna ayarla. Git kopyasında `git -C "$D" status --short` boşsa `git -C "$D" pull --ff-only` çalıştır. Değişiklik varsa önce yedekle. Güncel sürümü kurulum doktoruyla kontrol et. ZIP kurulumunda önce eski klasörü beceri dizininin dışına taşı, ardından yeni paketi aç. Kaldırmak için klasörü dışarı taşı ve yeni oturum aç. Bağlantı kullanıyorsan hedefin başka uygulamalarda da kullanılıp kullanılmadığını kontrol et.

## İlk karşılaştırma

Beceri klasöründe çalıştır. Windows’ta python3 yerine py -3 kullan.

```bash
python3 scripts/tarama.py ornekler/sonra.txt --onceki ornekler/once.txt
python3 scripts/bilgi_koruma.py ornekler/once.txt ornekler/sonra.txt
```

Tarama bulguları azalmalı. 12 sayısı ve “henüz açıklanmadı” anlamı korunmalı. Betik sayı kaybını işaretler. Olumsuzluğu ayrıca okuyarak kontrol et.
