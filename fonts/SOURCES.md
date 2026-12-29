# Bundled font sources

The font files in fonts/files were copied from the fixed font archive in
waggl/heroku-buildpack-system-fonts commit
e28fc370343a378f3353acdeb03debc8823b4189. AppleDouble ._ metadata entries
from that archive were intentionally excluded.
The machine-checkable manifest is files.sha256 and is verified during compile.
The 16791251-byte WenQuanYi Zen Hei file is stored as five lossless parts under
fonts/parts and reassembled in the runtime. parts.sha256 checks each part and
compile checks the reassembled file against the full SHA-256 below.

| File | Family | Version | Size | SHA-256 | Upstream source |
| --- | --- | --- | ---: | --- | --- |
| AkayaKanadaka-Regular.ttf | Akaya Kanadaka | 1.002 | 335888 | 7baf89dfd8d1b2cfc8a1f6cb0082cfddda0f7bcf0db2036143c8b298f607418d | https://github.com/vaishnavimurthy/Akaya-Kanadaka |
| Krub-Bold.ttf | Krub Bold | 1.000 | 82040 | c8c4a15abe3b2e829a9e3fa7eb4e595734b246f37a6f7e907d9a80f727c3539c | https://github.com/cadsondemak/Krub |
| Krub-Regular.ttf | Krub Regular | 1.000 | 82272 | c395c00e1e0d94809da929af1ffa95ecce1447faf777a2b1ae2f8099bea69230 | https://github.com/cadsondemak/Krub |
| wqy-microhei.ttc | WenQuanYi Micro Hei | 0.2.0-beta | 5177387 | e4bca8df123ce01b104780f576ea1a58b9a5ff1662a91124b6d3180cb6c88212 | http://wenq.org/ |
| wqy-zenhei.ttc | WenQuanYi Zen Hei | 0.9.45 | 16791251 | 79c18ebe7b811951e8311bad7103ebeae8c337ed9988ea69e8a78a66cfe029b9 | http://wenq.org/ |

## License mapping

- WenQuanYi Micro Hei: Apache License 2.0. See licenses/Apache-2.0.txt and
  licenses/WenQuanYiMicroHei-NOTICE.txt.
- WenQuanYi Zen Hei: GPL version 2 with font embedding exception. See
  licenses/GPL-2.0.txt and licenses/WenQuanYiZenHei-LICENSE.txt.
- Krub: SIL Open Font License 1.1. See licenses/Krub-OFL.txt.
- Akaya Kanadaka: SIL Open Font License 1.1. See
  licenses/AkayaKanadaka-OFL.txt.

The copyright, version, and license strings above were read from each font's
OpenType name table before the files were added.
