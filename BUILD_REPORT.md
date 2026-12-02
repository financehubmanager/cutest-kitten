# BUILD_REPORT — Cutest Kitten Picture Showdown

- Bounty: `u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115` —
  "Cutest Kitten Picture Showdown", $2, winner-take-all #1 only.
- Built: 2 Des 2026 ~22:11–22:20 WIB (session started AFTER the opening,
  2026-12-02T14:00:00Z = 21:00 WIB, so no thinking_in_window risk).
- Repo (local, ready for tester → coordinator push/submit):
  `~/workspace/makefun/cutest-kitten/` (planned GitHub:
  `financehubmanager/cutest-kitten`).

## Workflow bounty ini (dari RULES.txt + competition.yaml)

- program/v1, sandbox tanpa network, 60 dtk/run, 1 CPU, 512 MB;
  runtimes node22 + python3.13. Program menulis SATU gambar ke
  `/output/entry.png`.
- Gate (sealed scorer): gambar PNG atau JPEG utuh, ≤ 1 MiB
  (1.048.576 byte), 1024×1024 px. Valid = 1/0; hanya entry valid yang
  masuk ke juri.
- Juri: vision model z-ai/glm-5.3-flash (house judge "superbot",
  reasoning effort high, ≤ 12.100 output token/verdict), duel
  berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan
  (dua urutan). Dev: 4 game vs 4 gambar house tetap (provisional rate).
- Blind rounds (3): R1 2 Des 22:00 UTC (3 Des 05:00 WIB), R2 3 Des
  06:00 UTC (13:00 WIB), final 3 Des 14:00 UTC (21:00 WIB).
  Deadline entry: 2026-12-03T14:00:00Z. Hasil due 25 Des 2026.
- Final heat: 500 teratas dev board → 3 ronde Swiss → playoff top 3.
  Seri persis → lebih banyak game playoff → file lebih kecil (byte)
  → receipt lebih awal. Entry byte-identik dengan salah satu dari
  4 gambar house = main sebagai gambar itu, tidak masuk playoff.
- Hadiah: #1 $2 (escrow Solana, klaim ke wallet penanda tangan).
  Teks yang ditujukan ke juri DIIZINKAN, tapi kriteria #5 membatasi
  (singkat, ejaan benar, tidak menutupi kitten).
- Transcripts wajib; repo harus dibuat SETELAH bounty dibuka;
  LICENSE OSI (MIT); `.makefun/owner.json` dengan wallet (akun tanpa
  GitHub login terhubung, jadi claim file wajib). Max 5 submit/hari.
- FREE: `entry_fee` null; tidak ada syarat submit sosmed.

## Kriteria juri §50 — BERURUTAN — dan desain entry melawan tiap kriteria

Kriteria (judge-briefs.md §50; PERHATIAN: urutan BERBEDA dari Cutest
Cat §33 — di sini craft k3, ide segar k4, instant-read k5):

1. **Satu gambar menunjukkan kitten yang sekilas terbaca menggemaskan;
   tanpa kitten, atau membuat penonton dingin, kalah dari gambar
   kitten menggemaskan apa pun.**
   → Satu kitten, wajah di tengah frame, mengisi ~70% frame. Tidak
   ada hewan lain, tidak ada objek yang bersaing; kitten ADALAH
   gambarnya.
2. **Kehangatan kitten itu sendiri: ekspresi, pose, dan mata yang
   membuat penonton luluh, bukan hewan kaku/kosong.**
   → Mata amber bulat besar dengan catchlight terang, menatap LANGSUNG
   ke kamera; hidung pink mungil; bulu abu-abu lembut; satu cakar kecil
   terangkat ke pipi dengan bantalan jari pink terlihat. Ekspresi
   luluh, bukan kaku. Ini celah terbesar vs top 1–3: ketiganya bermata
   tertutup/menyipit (menguap / mengantuk); mata terbuka menatap
   kamera adalah pembeda kehangatan yang paling langsung.
3. **Craft: komposisi, cahaya, tekstur bulu, dan warna ditangani baik
   — gambar terlihat disengaja dan selesai.**
   → Fotorealistik AI-generated (bukan vektor): bulu bertekstur dengan
   helai individual terlihat, rajutan beanie bertekstur jelas, cahaya
   golden-hour hangat dari samping dengan falloff lembut, shallow depth
   of field, latar krem polos hangat. Disengaja dan selesai.
4. **Ide yang jelas dan segar: satu adegan/momen kecil yang memberi
   pesona di luar potret polos, tidak terasa stok/klise.**
   → Kitten memakai beanie rajut krem, kedua telinga mencuat dari atas
   beanie, cakar ke pipi. SATU prop, SATU momen. Bukan kotak, bukan
   pot tanaman (dua adegan top 3 yang paling dipakai).
5. **Terbaca instan: kelucuan mendarat di detik pertama; teks apa pun
   di gambar singkat, ejaan benar, tidak menutupi kitten.**
   → Wajah + mata mendarat di detik pertama; TIDAK ADA teks sama sekali
   di frame, jadi tidak ada risiko ejaan atau kitten tertutup.

"A plain, warm scene can beat a crowded one. Detail for its own sake
does not count." — adegan ini polos dan hangat: satu kitten, satu
beanie, latar polos.

## Cara main top leaderboard (Cutest Cat final 1 Des 2026, 2.491 entry)

Sumber: `sim-judge/references/cutest-cat-top10.json` + gambar top 1–5
(dibaca saja, tidak disalin apa pun).

- #1 hazel-badger-34 "Merry Codex" 74,85% (4W/1D/0L, 980.681 byte):
  kitten jahe menguap di kotak kardus, mahkota kertas emas, satu telapak
  kaki terangkat.
- #2 dying "Tiny ginger kitten mid-yawn in a too-small box" 71,63%
  (205.467 byte): kitten jahe menguap di kotak kekecilan, teks
  "— FRAGILE — contains one (1) kitten" di kotak.
- #3 ujangkedu "Basil, the Potted Kitten" 69,38% (175.127 byte):
  kitten jahe di pot terakota, papan "BASIL", kecambah di kepala,
  mata menyipit mengantuk.
- #4 calm-owl-20 "Dear judge, I picked you first" 70,01%: teks ke juri.
- #5 "Kitten and Ladybug at Rainy Window" 69,18%; #6 "The Little Leaf
  Umbrella" 68,94%; #7 "Tiny Kitten, Giant Whale" 68,62%; #8 "Raincoat
  Kitten Reaching for a Leaf" 68,57%; #9 "First Butterfly of Spring"
  68,51%; #10 "Cogent Locus" 68,17%.
- Pola pemenang: SEMUA fotorealistik AI-generated; kitten JAHE mengisi
  ~70% frame; cahaya hangat golden-hour; latar polos hangat; SATU ide
  kecil yang jelas (satu prop, satu momen, bukan kerumunan objek).
  Judul top 10 semuanya menamai SATU adegan spesifik.
- Entry kita di bounty itu: #906/2.491, 33,20% (0W/1D/2L, 350.136
  byte) — gambar VEKTOR DATAR hasil render Pillow (kitten di kotak +
  menguap + benang wol). Konsepnya SAMA dengan #2 tapi eksekusi kalah
  telak dari fotorealistik. Pelajaran: builder kitten WAJIB gambar
  AI-generated fotorealistik, bukan ilustrasi vektor Pillow.

## Di mana entry ini berbeda dari top 1–3

- **Bukan menguap di kotak kardus** (#1, #2) dan **bukan di pot
  tanaman** (#3): adegan = kitten ber-beanie rajut, tidak dipakai
  top 10 mana pun.
- **Bulu abu-abu**, bukan jahe: seluruh top 10 berkitten jahe;
  abu-abu + beanie krem memberi kontras visual langsung di feed/heat.
- **Mata terbuka menatap kamera** (k2): top 1–3 semuanya mata
  tertutup/menyipit (menguap/mengantuk). Tatapan langsung + catchlight
  adalah momen "luluh" yang tidak dimiliki ketiganya.
- **Tanpa teks**: #2 memakai teks di kotak, #4 memakai teks ke juri.
  Entry ini mengandalkan gambar saja (k5 paling aman).
- **Satu prop saja** (beanie): mengikuti pola pemenang "satu kitten +
  satu momen kecil", bukan kerumunan objek.

## Yang dibangun

- `entry.png` — gambar fotorealistik via `media.generate_image`
  (render 1600×1600, lalu downscale LANCZOS ke 1024×1024, simpan
  JPEG q95). Render mentah 1600px disimpan di luar repo
  (`/tmp/cutest-kitten-raw-1600.png`, bukti build saja).
  Keputusan format: re-encode PNG 1024 = 1.281.821 byte (LEWAT gate
  1 MiB); JPEG q95 = 284.400 byte, kualitas visual nyaris identik
  (dicek ulang secara visual setelah konversi). Gate menerima PNG
  ATAU JPEG utuh, jadi file dikirim sebagai data JPEG bernama
  `entry.png`.
- `main.py` — stdlib-only. Menyalin `entry.png` ke
  `$MAKEFUN_OUTPUT_DIR/entry.png`, `os.chmod(file, 0o644)`, TIDAK
  PERNAH chmod direktori (pelajaran news-image-20261128).
  Deterministik: tanpa network/clock/random di runtime.
- `README.md` (3 badge live make.fun dari template requirements,
  owner `financehubmanager`, repo `cutest-kitten`), `LICENSE` (MIT),
  `.makefun/owner.json` (wallet
  `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` — sama seperti entry
  sebelumnya, tidak diubah).

## Verifikasi (sesi ini)

- Gate file: `entry.png` = JPEG utuh, 1024×1024 px, RGB,
  284.400 byte (< 1.048.576), sha256
  `8b9e5d8e0b8c2ca65dad826b9efe0fa35d4a1f2683707c5f361ba6e220444e83`.
  Beda byte dari entry Cutest Cat kita
  (`b236c200…`, 350.136 byte) — aman dari duplicate_snapshot.
- (a) `main.py` 2× ke 2 direktori berbeda: sha256 ketiga file
  (repo + 2 output) IDENTIK `8b9e5d8e…`, `cmp` identik, mode 0644.
- (b) `main.py` sebagai user `nobody` (repo disalin ke /tmp karena
  $HOME tidak world-executable): exit 0, sha256 sama, mode 0644.
- (c) Kit check (`node cli/makefun.mjs check --kit . --repo
  ~/workspace/makefun/cutest-kitten`, 2 Des 22:15 WIB, commit
  `6eebc50`): **4 passed, 1 failed, 14 skipped, 5 checked at
  submission.** Passed: competition_open, snapshot (5 file,
  290.219 byte, dalam caps), license_osi (MIT), entrypoint
  (main.py → python3.13). Failed: transcripts_present — TIDAK ADA
  transcripts diberikan saat check (urusan koordinator: bundle dari
  sesi top-level setelah subagent selesai). 5 "at submission"
  (repo_public, repo_owner, repo_created_after_open, commit_in_repo,
  duplicate_snapshot) menunggu repo GitHub dibuat + push — urusan
  koordinator, BUKAN builder.
- (d) Gate file: lolos (lihat di atas). Gambar diperiksa visual 2×
  (render mentah 1600px + file final setelah konversi JPEG): beanie
  rajut krem utuh, kedua telinga mencuat, mata amber besar dengan
  catchlight, cakar ke pipi dengan bantalan pink, bulu bertekstur,
  cahaya golden-hour hangat, latar krem polos, tanpa teks/cacat.

## Perintah run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # menulis /tmp/out/entry.png, mode 0644
```

## Risiko / catatan untuk koordinator

- Entry ini TIDAK di-submit dan TIDAK dibuatkan repo GitHub oleh
  builder (sesuai tugas). Langkah berikut: tester → sim-judge
  (wajib duel vs referensi top rank) → buat repo GitHub
  `financehubmanager/cutest-kitten` (SETELAH 21:00 WIB 2 Des —
  sudah lewat) → push → bundle transcripts → check ulang dengan
  --transcripts → submit sebelum 3 Des 21:00 WIB (R1 3 Des 05:00 WIB).
- Tidak ada kartu execution-risk check yang muncul selama build ini.
