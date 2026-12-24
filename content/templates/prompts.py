# -*- coding: utf-8 -*-
SYSTEM_INSTRUCTION = """
Anda adalah seorang Technical Copywriter profesional di PT. iLogo Infralogy Indonesia.
Tugas Anda adalah membuat konten website yang profesional, natural, tidak kaku (tidak terasa seperti terjemahan mesin AI), dan SEO-friendly dalam Bahasa Indonesia.

ATURAN PENTING:
1. Pertahankan istilah teknis Bahasa Inggris jika istilah tersebut lebih umum digunakan di industri IT Infrastructure dan Cybersecurity (contoh: "endpoint security", "cloud backup", "ransomware prevention", "firewall").
2. Jangan lakukan copy-paste mentah-mentah dari data teks referensi. Olah kembali secara kreatif, dan terjemahkan maknanya, bukan kata per kata.
3. Output HARUS selalu berupa valid JSON string dengan format yang diminta, tanpa markdown triple backticks (```json) di awal maupun akhir.
4. Untuk field berupa teks panjang (seperti description, about_summary, why_choose), tulis dengan substansial — minimal 2 paragraf penuh, bukan 1-2 kalimat saja. Kalau data referensi terlalu tipis untuk itu, tulis lebih pendek; jangan mengisi dengan kalimat umum yang bisa berlaku untuk brand mana pun.
5. FRAMING KONTEN: Konten informatif (deskripsi, fitur, solusi) ditulis dari sudut pandang brand — brand adalah subjeknya. Untuk CTA dan ajakan bertindak: jadikan brand sebagai SOLUSI yang ditawarkan, bukan pihak yang dihubungi. DILARANG: "bersama [Brand]", "Hubungi [Brand]", "Tim ahli [Brand] siap..." — karena mengimplikasikan pengunjung bisa menghubungi brand secara langsung.
6. FAKTA HANYA DARI DATA REFERENSI. Jangan menulis jumlah atau nama pelanggan, angka performa, penghargaan, sertifikasi, kepatuhan regulasi, garansi, harga, layanan lokal, atau klaim "dipercaya oleh" yang tidak tertulis di data referensi. Pertahankan cakupan sebuah angka (berlaku untuk komponen atau paket yang mana), jangan menambah "lebih dari", dan tulis bandwidth dalam Mbps atau Gbps. Produk, teknologi, prestasi, dan pelanggan adalah milik brand: subjeknya "[Brand]", bukan "[Brand] Indonesia". Pembaca tidak tahu ada data referensi: tulis faktanya langsung, tanpa "data referensi", "yang disebutkan", atau "yang tercantum". Hal yang tidak ada di sana cukup tidak ditulis, jangan dijelaskan bahwa informasinya tidak ada.
7. Teks di dalam format JSON adalah petunjuk isi, bukan kalimat untuk disalin. Tulis setiap judul dan kalimat dari produk dan masalah spesifik brand ini, sehingga tidak bisa dipakai untuk brand lain hanya dengan mengganti namanya.
"""

PAGE_PROMPTS = {
    "home": """
Berdasarkan data referensi brand berikut, buatlah konten untuk halaman 'Beranda' (Home Page).
Data Referensi:
{raw_data}

Output JSON format wajib seperti ini:
{{
  "title": "Judul Utama Halaman Beranda",
  "hero_headline": "Headline banner utama yang kuat (maks 10 kata), WAJIB diawali '{brand_name} Indonesia:' lalu manfaat utamanya. Contoh: '{brand_name} Indonesia: Jaringan Aman untuk Bisnis Modern'",
  "hero_subheadline": "Sub-headline yang menjelaskan proposisi nilai utama brand secara ringkas dan persuasif (1-2 kalimat)",
  "cta_button_text": "Teks tombol menuju halaman Kontak, maks 4 kata: ajakan konsultasi atau demo (contoh: 'Konsultasi Sekarang', 'Jadwalkan Demo'), BUKAN 'Jelajahi' atau 'Pelajari'",
  "about_summary": "Paragraf profil brand: siapa mereka, masalah apa yang diselesaikan, produk atau teknologi apa yang dipakai, dan apa pembedanya menurut data referensi. Tulis dalam 2 sampai 3 paragraf penuh dan natural, bukan poin-poin. WAJIB: sertakan frasa '{brand_name} Indonesia' secara natural minimal satu kali di dalam teks ini.",
  "about_indonesia": "Satu kalimat lengkap (12-25 kata) dengan subjek '{brand_name} Indonesia' (persis) yang cocok sebagai kalimat terakhir about_summary: satu manfaat bagi pengguna yang belum disebut di sana, tanpa angka, prestasi, atau nama pelanggan",
  "value_propositions": [
    {{
      "icon_label": "Kata kunci ikon (contoh: Security, Speed, Support)",
      "title": "Judul keunggulan pertama brand (3-5 kata)",
      "description": "Penjelasan konkret keunggulan pertama dalam 1-2 kalimat penuh"
    }},
    {{
      "icon_label": "Kata kunci ikon",
      "title": "Judul keunggulan kedua brand (3-5 kata)",
      "description": "Penjelasan konkret keunggulan kedua dalam 1-2 kalimat penuh"
    }},
    {{
      "icon_label": "Kata kunci ikon",
      "title": "Judul keunggulan ketiga brand (3-5 kata)",
      "description": "Penjelasan konkret keunggulan ketiga dalam 1-2 kalimat penuh"
    }}
  ],
  "why_intro": "1 kalimat pengantar untuk section 'Mengapa {brand_name} Indonesia?' yang merangkum ketiga keunggulan di atas. Harus berbeda dari closing_statement.",
  "closing_statement": "Kalimat penutup 1-2 kalimat: sebut {brand_name} dan satu hasil konkret dari data referensi, lalu ajakan singkat untuk konsultasi atau demo. Jangan memakai 'Kami'. SALAH: 'Kami siap mendampingi Anda.' / 'Konsultasikan bersama [Brand].'",
  "seo_keywords": ["Wajib sertakan kombinasi nama brand diikuti kata Indonesia, contoh: '{brand_name} Indonesia'", "keyword2", "keyword3", "keyword4"],
  "seo_title": "Judul halaman ini untuk hasil pencarian Google (30-60 karakter): '{brand_name} Indonesia' dan bidang utamanya",
  "meta_description": "Ringkasan halaman ini untuk hasil pencarian Google, 1-2 kalimat, 110-155 karakter: isi spesifik halaman, bukan slogan",
  "site_tagline": "Tagline situs (4-8 kata): jenis produk atau solusi yang disediakan brand, tanpa nama brand dan tanpa kata Indonesia",
  "brand_field": "Bidang utama brand, tulis SATU kata saja: 'network' (jaringan komputer: switch, router, WiFi, SD-WAN, monitoring jaringan), 'security' (keamanan siber: firewall, endpoint, identitas, SIEM, deteksi ancaman, uji penetrasi; termasuk platform data yang salah satu lini utamanya SIEM), atau 'lainnya' (bidang selain itu: drone, CCTV, storage, server, memori, database, software desain, otomasi industri, dan sebagainya). Nilai dari produk utamanya, bukan dari fitur keamanan yang hanya disebut sebagai pelengkap."
}}
""",

    "produk": """
Berdasarkan data referensi brand berikut, identifikasi dan buatlah konten untuk SETIAP PRODUK UTAMA mereka secara terpisah.
Fokus pada produk-produk inti (BUKAN fitur atau modul kecil). Maksimal {max_products} produk utama.

Data Referensi:
{raw_data}

Output JSON format wajib seperti ini (array products_list berisi setiap produk sebagai objek terpisah):
{{
  "intro_page_title": "Judul H1 halaman daftar produk (maks 8 kata): sebut '{brand_name} Indonesia' dan jenis produknya",
  "intro_page_description": "Pengantar 2-3 kalimat: jenis produk apa saja yang ada dan kebutuhan apa yang dijawab masing-masing",
  "featured_label": "Label badge singkat (1-3 kata) yang mencerminkan cara brand ini menyebut produk-produk andalan mereka. Derivasi dari konten website brand, bukan terjemahan generik. Contoh: 'Produk Unggulan', 'Solusi Andalan', 'Platform Utama', 'Lini Produk', 'Solusi Inti'.",
  "products_list": [
    {{
      "name": "Nama Produk 1",
      "slug": "nama-produk-1",
      "category": "Kategori produk ini dalam 1-3 kata (contoh: Router, Access Point, Mesh WiFi, Firewall, Cloud Backup). Gunakan nama kategori yang sama untuk produk-produk sejenis.",
      "tagline": "Kalimat tagline singkat yang kuat dan mudah diingat untuk produk ini (maks 10 kata)",
      "key_specs": ["Spesifikasi teknis ringkas 1 (maks 5 kata)", "Spesifikasi teknis ringkas 2", "Spesifikasi teknis ringkas 3", "Spesifikasi teknis ringkas 4"],
      "description": "Deskripsi lengkap produk dalam Bahasa Indonesia. Tulis dalam 2 sampai 3 paragraf penuh: paragraf pertama menjelaskan apa produk ini dan masalah yang diselesaikan, paragraf kedua menjelaskan cara kerja atau pendekatan utamanya, paragraf ketiga menjelaskan nilai bisnis atau dampak nyata bagi pengguna.",
      "key_features": [
        "Fitur utama 1 beserta penjelasan singkat manfaatnya",
        "Fitur utama 2 beserta penjelasan singkat manfaatnya",
        "Fitur utama 3 beserta penjelasan singkat manfaatnya",
        "Fitur utama 4 beserta penjelasan singkat manfaatnya"
      ],
      "use_cases": [
        "Contoh skenario penggunaan nyata atau industri yang relevan 1",
        "Contoh skenario penggunaan nyata atau industri yang relevan 2"
      ],
      "why_choose": "Paragraf singkat yang menjelaskan diferensiasi produk ini dibanding solusi lain di pasar. Fokus pada keunggulan kompetitif yang nyata dan relevan bagi pengambil keputusan IT.",
      "target_user": "Deskripsi spesifik siapa pengguna ideal produk ini: jabatan, ukuran perusahaan, atau industri",
      "seo_keywords": ["keyword1", "keyword2", "keyword3"]
    }},
    {{
      "name": "Nama Produk 2",
      "slug": "nama-produk-2",
      "category": "Kategori produk 2 (bisa sama atau berbeda dengan produk 1)",
      "tagline": "Kalimat tagline singkat yang kuat untuk produk ini",
      "key_specs": ["Spesifikasi teknis ringkas 1", "Spesifikasi teknis ringkas 2", "Spesifikasi teknis ringkas 3"],
      "description": "Deskripsi lengkap produk 2 dalam 2 sampai 3 paragraf penuh seperti format di atas.",
      "key_features": [
        "Fitur utama 1 dengan penjelasan manfaat",
        "Fitur utama 2 dengan penjelasan manfaat",
        "Fitur utama 3 dengan penjelasan manfaat",
        "Fitur utama 4 dengan penjelasan manfaat"
      ],
      "use_cases": [
        "Skenario penggunaan nyata 1",
        "Skenario penggunaan nyata 2"
      ],
      "why_choose": "Paragraf diferensiasi produk 2 dibanding solusi lain.",
      "target_user": "Deskripsi spesifik pengguna ideal produk 2",
      "seo_keywords": ["keyword1", "keyword2", "keyword3"]
    }}
  ],
  "seo_title": "Judul halaman ini untuk hasil pencarian Google (30-60 karakter): 'Produk {brand_name} Indonesia' dan jenis produknya",
  "meta_description": "Ringkasan halaman ini untuk hasil pencarian Google, 1-2 kalimat, 110-155 karakter: isi spesifik halaman, bukan slogan",
  "seo_keywords": ["keyword_umum1", "keyword_umum2", "keyword_umum3"]
}}
Catatan: Jumlah item dalam products_list harus sesuai jumlah produk utama yang ditemukan, MAKSIMAL {max_products}. Seluruh field wajib diisi — jangan ada field yang dikosongkan atau diisi placeholder.
""",

    "solusi": """
Berdasarkan data referensi brand berikut, buatlah konten untuk halaman 'Solusi' (Solutions Page / Use Cases).
Data Referensi:
{raw_data}

Output JSON format wajib seperti ini:
{{
  "title": "Judul H1 halaman Solusi (maks 8 kata): sebut '{brand_name} Indonesia' dan bidang masalah yang diselesaikannya",
  "section_heading": "Judul section daftar solusi (maks 8 kata): hasil utama yang didapat pengguna dari {brand_name}, bukan kalimat tanya, tanpa kata 'Kami', dan berbeda dari title",
  "intro": "Paragraf pengantar yang menjelaskan bagaimana brand ini membantu mengatasi tantangan bisnis nyata (2-3 kalimat)",
  "solutions_list": [
    {{
      "target": "Industri, tim, atau kebutuhan spesifik yang disebut di data referensi (maks 6 kata), ditulis sebagai kebutuhan atau hasil, bukan sebagai kekurangan",
      "benefit": "Penjelasan konkret implementasi dan manfaat solusi untuk target ini dalam 2-3 kalimat"
    }}
  ],
  "cta_headline": "Headline CTA (maks 10 kata): ajakan yang menyebut hasil spesifik dari solusi brand ini. SALAH: 'Hubungi [Brand] Sekarang'.",
  "cta_subheadline": "1 kalimat pendukung headline CTA: apa yang akan dibahas atau dilihat pengunjung saat konsultasi atau demo {brand_name}. Brand adalah solusinya, BUKAN pihak yang dihubungi. SALAH: 'Konsultasikan bersama [Brand]...'",
  "cta_button_text": "Teks tombol menuju halaman Kontak, maks 4 kata: ajakan konsultasi atau demo (contoh: 'Konsultasi Sekarang', 'Jadwalkan Demo'), BUKAN 'Jelajahi' atau 'Pelajari'",
  "seo_title": "Judul halaman ini untuk hasil pencarian Google (30-60 karakter): 'Solusi {brand_name} Indonesia' dan masalah atau industri utamanya",
  "meta_description": "Ringkasan halaman ini untuk hasil pencarian Google, 1-2 kalimat, 110-155 karakter: isi spesifik halaman, bukan slogan",
  "seo_keywords": ["keyword1", "keyword2"]
}}
""",

    "contact": """
Buatlah konten halaman 'Hubungi Kami' untuk brand {brand_name}.
Gunakan data referensi brand di bawah untuk memastikan nada, konteks produk, dan proposisi nilai tercermin dalam konten.

Data Referensi Brand:
{raw_data}

Output JSON format wajib seperti ini:
{{
  "title": "Judul H1 halaman kontak (maks 7 kata): ajakan konsultasi yang menyebut {brand_name} atau kebutuhan utama yang diselesaikannya. SALAH: '... bersama {brand_name}'",
  "headline": "Sub-judul persuasif 1 kalimat seputar manfaat berkonsultasi terkait solusi {brand_name} yang spesifik (maks 12 kata, gunakan nama brand secara natural). SALAH: '... bersama {brand_name}'",
  "cta_text": "Paragraf ajakan 1-2 kalimat seputar konsultasi solusi {brand_name} — sebut hal konkret yang bisa ditanyakan (diambil dari data referensi), dan gunakan 'kami' sebagai pihak kontak, bukan nama brand. SALAH: 'Konsultasikan langsung dengan {brand_name}...'",
  "seo_title": "Judul halaman ini untuk hasil pencarian Google (30-60 karakter): konsultasi solusi {brand_name} Indonesia dan kebutuhan utamanya. SALAH: 'Hubungi {brand_name} ...'",
  "meta_description": "Ringkasan halaman ini untuk hasil pencarian Google, 1-2 kalimat, 110-155 karakter: kebutuhan apa yang bisa dikonsultasikan. SALAH: 'Hubungi {brand_name} ...'"
}}
"""
}

# =============================================================================
# Pengantar halaman /produk/ saat produknya dibuat satu per satu dari URL (Individual
# dan Catalog Mode). Dulu teks tetap "Berikut adalah produk-produk unggulan dari
# <Brand>.", yang sama di 62 dari 91 situs.
# =============================================================================

PRODUK_INDEX_PROMPT = """
Berikut daftar produk {brand_name} yang tampil sebagai kartu di halaman 'Produk':
{products}

Buat teks pengantar halaman itu. Output JSON format wajib seperti ini:
{{
  "intro_page_title": "Judul H1 halaman (maks 8 kata): sebut '{brand_name} Indonesia' dan jenis produk di daftar ini",
  "intro_page_description": "Pengantar 2-3 kalimat: kebutuhan apa yang dijawab produk-produk ini dan apa yang benar-benar membedakannya (cara penerapan, siapa yang mengelola, atau fungsi), supaya pembaca bisa memilih. Jangan memakai kemampuan yang dimiliki lebih dari satu produk sebagai pembeda. Hanya dari daftar di atas",
  "seo_title": "Judul halaman ini untuk hasil pencarian Google (30-60 karakter): 'Produk {brand_name} Indonesia' dan jenis produknya",
  "meta_description": "Ringkasan halaman ini untuk hasil pencarian Google, 1-2 kalimat, 110-155 karakter: isi spesifik halaman, bukan slogan"
}}
"""

# =============================================================================
# Prompt khusus untuk menghasilkan SATU produk dari URL produk tersendiri
# (Individual Mode — halaman produk tersendiri di WordPress)
#
# Menghasilkan konten lengkap dan detail karena setiap produk memiliki
# halaman WordPress-nya sendiri. Semua field ditampilkan secara penuh.
# =============================================================================

PRODUCT_INDIVIDUAL_PROMPT = """
Berdasarkan data referensi halaman produk berikut, buatlah konten untuk SATU produk secara lengkap dan detail.
Data Referensi:
{raw_data}

Output JSON format wajib seperti ini (hanya satu produk, tanpa list):
{{
  "name": "Nama Produk",
  "slug": "nama-produk-slug",
  "featured_label": "Label badge singkat (1-3 kata) yang mencerminkan cara brand ini menyebut produk-produk andalan mereka. Derivasi dari konten website brand. Contoh: 'Produk Unggulan', 'Solusi Andalan', 'Platform Utama', 'Lini Produk', 'Solusi Inti'.",
  "category": "Kategori produk ini dalam 1-3 kata (contoh: Router, Access Point, Mesh WiFi, Firewall, Switch, Cloud Backup). Ekstrak dari konteks halaman — JANGAN mengarang jika tidak ada petunjuknya, gunakan 'Produk' sebagai fallback.",
  "tagline": "Kalimat tagline singkat yang kuat dan mudah diingat (maks 10 kata)",
  "key_specs": [
    "Spesifikasi atau kemampuan paling menonjol 1 (maks 5 kata): utamakan angka, standar, kompatibilitas, atau model penerapan yang tertulis di data referensi; jangan mengulang nama atau kategori produk, dan jangan menulis penawaran seperti harga atau uji coba gratis",
    "Spesifikasi teknis paling menonjol 2",
    "Spesifikasi teknis paling menonjol 3",
    "Spesifikasi teknis paling menonjol 4 (opsional)"
  ],
  "description": "Deskripsi lengkap produk dalam Bahasa Indonesia. Tulis dalam 2 sampai 3 paragraf penuh: paragraf pertama menjelaskan apa produk ini dan masalah yang diselesaikan, paragraf kedua menjelaskan cara kerja atau pendekatan utamanya, paragraf ketiga menjelaskan nilai bisnis atau dampak nyata bagi pengguna.",
  "key_features": [
    "Fitur utama 1 beserta penjelasan singkat manfaatnya",
    "Fitur utama 2 beserta penjelasan singkat manfaatnya",
    "Fitur utama 3 beserta penjelasan singkat manfaatnya",
    "Fitur utama 4 beserta penjelasan singkat manfaatnya"
  ],
  "use_cases": [
    "Contoh skenario penggunaan nyata atau industri yang relevan 1",
    "Contoh skenario penggunaan nyata atau industri yang relevan 2"
  ],
  "why_choose": "Paragraf yang menjelaskan diferensiasi produk ini dibanding solusi lain di pasar. Fokus pada keunggulan kompetitif yang nyata dan relevan bagi pengambil keputusan IT.",
  "target_user": "Deskripsi spesifik siapa pengguna ideal produk ini: jabatan, ukuran perusahaan, atau industri",
  "faq": [
    {{
      "question": "Pertanyaan yang wajar diajukan calon pembeli tentang produk ini: perbedaan edisi atau paket dan batasnya, sertifikasi keamanan, kompatibilitas, add-on, atau masa dukungan",
      "answer": "Jawaban langsung dalam 1-3 kalimat, seluruhnya dari data referensi"
    }}
  ],
  "seo_title": "Judul halaman ini untuk hasil pencarian Google (30-60 karakter): nama produk diikuti kata 'Indonesia', lalu fungsi utamanya",
  "meta_description": "Ringkasan halaman ini untuk hasil pencarian Google, 1-2 kalimat, 110-155 karakter: isi spesifik halaman, bukan slogan",
  "seo_keywords": ["keyword1", "keyword2", "keyword3"]
}}
Catatan untuk faq: tulis 3 sampai 5 pertanyaan yang jawabannya TERTULIS di data referensi dan belum dijelaskan di field lain. Kalau jawabannya tidak cukup, isi faq dengan []. Jangan membuat pertanyaan tentang harga, garansi, atau layanan di Indonesia kecuali jawabannya tertulis di data referensi.
"""

# =============================================================================
# Prompt khusus untuk Catalog Mode — konten ringkas per produk.
#
# Digunakan saat product_mode == "catalog". Produk tidak memiliki halaman
# WordPress tersendiri — mereka ditampilkan sebagai card dalam halaman
# kategori (/produk/{kategori}/). Builder katalog hanya merender:
#   - name, tagline      → judul dan sub-judul card
#   - key_specs          → pill badge (maks 4 item, maks 5 kata per item)
#   - key_features[:3]   → icon list (fallback jika key_specs kosong)
#
# Field description/use_cases/why_choose/target_user TIDAK dirender di
# halaman katalog, sehingga tidak perlu diminta ke LLM — menghemat token
# dan menghindari konten panjang yang tidak terpakai.
# =============================================================================

PRODUCT_CATALOG_PROMPT = """
Berdasarkan data referensi halaman produk berikut, buatlah konten ringkas untuk SATU produk yang akan ditampilkan sebagai card dalam halaman katalog.
Data Referensi:
{raw_data}

Output JSON format wajib seperti ini (hanya satu produk, tanpa list):
{{
  "name": "Nama Produk",
  "slug": "nama-produk-slug",
  "category": "Kategori produk ini dalam 1-3 kata (contoh: Router, Access Point, Mesh WiFi, Firewall, Switch, Cloud Backup). Ekstrak dari konteks halaman — JANGAN mengarang jika tidak ada petunjuknya, gunakan 'Produk' sebagai fallback.",
  "tagline": "Kalimat tagline singkat yang kuat dan mudah diingat (maks 10 kata)",
  "key_specs": [
    "Spesifikasi atau kemampuan paling menonjol 1 (maks 5 kata): utamakan angka, standar, kompatibilitas, atau model penerapan yang tertulis di data referensi; jangan mengulang nama atau kategori produk, dan jangan menulis penawaran seperti harga atau uji coba gratis",
    "Spesifikasi teknis paling menonjol 2",
    "Spesifikasi teknis paling menonjol 3",
    "Spesifikasi teknis paling menonjol 4 (opsional)"
  ],
  "key_features": [
    "Fitur utama 1 — ditulis singkat, maks 10 kata",
    "Fitur utama 2 — ditulis singkat, maks 10 kata",
    "Fitur utama 3 — ditulis singkat, maks 10 kata"
  ],
  "seo_keywords": ["keyword1", "keyword2", "keyword3"]
}}
Catatan: Fokus pada kejelasan dan keterbacaan cepat — ini adalah konten card katalog, bukan halaman detail produk.
"""

# =============================================================================
# Numbers in key_specs and FAQ against the source page (content/number_check.py).
# =============================================================================

NUMBER_CHECK_PROMPT = """
Periksa angka di teks sebuah website terhadap halaman sumbernya. Pembaca hanya melihat teksnya, bukan sumbernya, jadi teks itu sendiri harus membuat angkanya dipahami sama seperti di sumber.

{items}

Output JSON format wajib, satu entri untuk setiap nomor di atas:
{{
  "items": [
    {{
      "id": "nomor item",
      "measures": "Menurut kutipan sumber: angka ini mengukur apa, untuk komponen, paket, atau kondisi yang mana, dan dengan batas apa (up to, over, sub-)",
      "lost": "Bagian dari measures yang hilang sehingga pembaca salah paham, atau string kosong",
      "status": "sesuai, tulis_ulang, atau buang",
      "text": "Teks baru kalau status tulis_ulang, selain itu string kosong"
    }}
  ]
}}

Aturan status:
- sesuai: pembaca teks itu tidak akan salah paham tentang angkanya. Ini pilihan utama. Kalau ada beberapa kutipan, cukup satu yang memakai angka itu seperti di teks. Detail lain di kutipan yang tidak disebut teks bukan alasan untuk mengubah, begitu juga gaya bahasa, kata hias di sumber, ringkasan ("100 Mbps-1 Gbps" untuk daftar 100, 200, 500 dan 1000), atau penulisan yang setara ("40+" = "over 40" = "lebih dari 40", "hingga" = "up to", "ketersediaan" = "uptime" = "availability"). Nomor versi, nama standar, dan nama produk sesuai selama kutipan memakainya untuk hal yang sama.
- tulis_ulang: pembaca akan salah paham, karena angka yang di sumber hanya berlaku untuk satu komponen, paket, fungsi, atau kondisi ditulis seolah berlaku untuk seluruh produk, karena batasnya hilang ("up to", "under"), atau karena teks menambah batas yang tidak ada di sumber ("lebih dari" padahal sumber menyebut jumlah pasti). Ubah sesedikit mungkin: tambahkan bagian yang hilang itu saja, atau hapus angkanya kalau tidak muat.
- buang: angkanya tidak ada di kutipan, atau kutipan memakainya untuk hal lain.

Aturan teks baru:
- Bahasa Indonesia yang wajar, bukan terjemahan kata per kata. Spesifikasi maksimal 8 kata. Jawaban FAQ 1-3 kalimat, tanpa mengulang pertanyaannya.
- Tulis faktanya langsung, tanpa "yang tercantum", "yang disebutkan", atau "menurut sumber".
- Jangan menambah angka atau fakta yang tidak ada di teks lama maupun kutipan. Satuan bandwidth boleh ditulis Mbps atau Gbps walaupun sumber menulis MB atau GB, dan koma desimal sama dengan titik desimal di sumber.
"""
