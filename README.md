# MenuForge

Build a restaurant menu in Azerbaijani, Turkish and English. Export a single HTML file that customers can open on their phones. No build step, server or API key required.

[Deploy the editor to Netlify](https://app.netlify.com/start/deploy?repository=https://github.com/usercrusher18/MenuForge) · [Download source](https://github.com/usercrusher18/MenuForge/archive/refs/heads/main.zip)

## Azərbaycanca

1. Arxivdən index.html faylını çıxarıb brauzerdə aç. **Redaktə** düyməsinə bas.
2. Restoranın adını və WhatsApp biznes nömrəsini ölkə kodu ilə yalnız rəqəmlərlə yaz. Mövzunu seç. Yeməkləri və qiymətləri dəyiş, **Saxla** düyməsinə bas.
3. Yenidən **Redaktə** bölməsinə keç. **↓ index.html** ilə müştəri menyusunu ayrıca qovluğa endir. Orijinal redaktoru saxla.
4. Həmin qovluğu [Netlify Drop](https://app.netlify.com/drop) vasitəsilə yayımla. Açıq HTTPS ünvanını redaktordakı URL sahəsinə yapışdır. QR.svg faylını endir və çapdan əvvəl telefonla yoxla.
5. Qiymət dəyişəndə eyni sayta yenidən yüklə. Ünvan dəyişməsə, QR kodu yeniləməyə ehtiyac yoxdur.

## English

Open index.html and choose EN → Edit. Pick one of ten themes. Enter prices in AZN and a public WhatsApp number with country code, digits only. Blank TR and EN names fall back to AZ. Save, reopen Edit and download the customer index.html into a separate folder. Deploy that folder on any static host. Paste its HTTPS URL into the editor to generate the printable SVG locally.

## Türkçe

TR → Düzenle ile ürünleri değiştirip kaydet. Düzenleyiciyi tekrar açıp müşteri dosyasını ayrı bir klasöre indir. Klasörü yayımla ve HTTPS adresini girerek QR kodunu indir.

## Data and limits

The deploy button publishes the editor. Each browser keeps one local draft. Clearing site data loses it. Exported snapshots ignore local drafts and hide editing controls. All exported fields including the business number are public. Never enter secrets. WhatsApp opens a draft for customer review. Confirm prices and availability with the restaurant. There is no payment processing, order database or shared admin account.

## Development

The last script in index.html contains the application. The preceding script bundles qrcode-generator 2.0.4 by Kazuhiko Arase under MIT for offline use. Run the mobile smoke test from the repository root with Python 3.

    python -m pip install playwright
    python -m playwright install chromium
    python test.py

Contributions welcome. Include reproduction steps, language and viewport for UI issues. Test both the editor and exported snapshot before opening a pull request.

MIT licensed. See LICENSE.
