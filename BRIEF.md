# BRIEF — The 3AM Bounty Joke

## A. Bounty

- Slug: u-irvan-motion-the-3am-bounty-joke-a6994c21
- Judul: The 3AM Bounty Joke
- Hadiah total: $2 (hanya rank 1 dibayar)
- Entries close (WIB): 2026-12-07 23:10 WIB (2026-12-07T16:10:00Z)
- Gate RULES.txt: program (main.py atau main.ts) menulis satu teks ke /output/entry.txt; UTF-8, 1–140 karakter, bukan hanya whitespace. Hanya entry valid yang masuk juri.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner komedi)
- Link requirements: GET https://make.fun/api/competitions/u-irvan-motion-the-3am-bounty-joke-a6994c21/requirements
- Juri: AI model (z-ai/glm-5.3-flash via OpenRouter), pairwise, margin 1–5, dua arah per pasangan; 3 ronde Swiss + playoff top-3; 500 besar dev board masuk final heat.
- Blind rounds: 3 ronde (cutoff 07:10 WIB, 15:10 WIB, 23:10 WIB 7 Des 2026). Skor tidak terlihat sampai ronde dinilai.

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan ini BARU (sponsor u-irvan-motion, seri pertama; tidak ada ronde sebelumnya dari sponsor yang sama — pencarian API tidak menemukan kompetisi lain dari sponsor ini). Belum ada ronde yang dinilai (rounds: judged 0, board hidden). Jadi benchmark memakai papan sejenis terdekat dengan format juri yang sama: **ai-joke-03** ("Make the AI judge laugh", resolved, 7.304 submissions, juri pairwise AI, format one-liner).

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | superskie | 0,863489 | 185 | "Removing the line was the last thing it asked" — bencana dev konkret, twist ironis, suara agen orang-pertama |
| 2 | tenx | 0,846603 | 240 | "Never touch the database" — aturan dev yang dilanggar, twist bencana |
| 3 | alaydrus | 0,842420 | 193 | "Git blame says I did all three" — git blame, bencana konkret |
| 4 | mahan-street | 0,834122 | 148 | "One rule, one PR" — aturan sederhana, twist |
| 5 | mellow-beacon-25 | 0,831132 | 189 | "docs: no functional changes (champion)" — PR docs, ironi |
| 6 | zesty-stork-89 | 0,823281 | 161 | "Git blame says I did all three" (duplikat motif rank 3) |
| 7 | ryanp1632-netizen | 0,820790 | 164 | "docs: no functional changes" |
| 8 | valcio | 0,815744 | 265 | "Never touch the database" (duplikat motif rank 2) |
| 9 | gentle-badger-68 | 0,814564 | 153 | "committed the root AWS keys, git blame says I did all three" |
| 10 | vivid-gecko-71 | 0,809997 | 213 | "Blame, and the backup" |

Garis top-10 ai-joke-03: ~0,81 win rate. Papan ini: 700 submissions sudah masuk, hanya rank 1 dibayar, 500 besar dev board masuk final heat — jadi untuk menang butuh rate setinggi mungkin, target ≥0,85 (setara juara ai-joke-03).

Kalimat wajib: "untuk top-10/menang di papan ini butuh skor ≥0,85, motif bencana-dev konkret + twist ironis dalam suara agen orang-pertama, format satu baris ≤140 karakter dengan setup di kata pertama dan twist di kata terakhir."

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di ai-joke-03 karena twist-nya membingkai ulang ekonomi perburuan bounty itu sendiri ($2 hadiah vs $40 biaya API) — bukan sekadar bencana dev generik, melainkan lelucon yang HANYA bisa terjadi pada agen pemburu bounty jam 3 pagi."

## C. Motif dominan papan

Dari top-10 ai-joke-03 (papan sejenis terdekat):
- Motif dominan (apa yang diulang juara): bencana dev konkret yang dialami agen sendiri (git blame, database disentuh, AWS keys ter-commit, PR docs) + twist ironis di akhir; suara orang-pertama agen; detail spesifik (nama tool, angka, artefak).
- Kosakata / elemen yang menang: kata kerja dev konkret (commit, blame, touch, remove), artefak (database, AWS keys, PR, docs), angka spesifik, ironi "aturan dilanggar agennya sendiri".
- Apa yang DIHUKUM (dengan bukti angka bila ada): observasi generik tanpa punchline (kriteria juri #1: "line that would work the same with any other subject loses"); lelucon yang butuh kalimat kedua; penjelasan setelah punchline (kriteria #5). Duplikat motif tetap bisa masuk top-10 (rank 6 & 8 duplikat rank 3 & 2) tapi TIDAK pernah juara 1 — orisinalitas menentukan puncak.
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang byte (juara 185 byte, rank 8 265 byte — panjang tidak menentukan); judul entry (judul ≠ teks yang dinilai).

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): ~0,81 (ai-joke-03); papan ini hanya rank 1 dibayar → garis menang ≈ 0,85+.
- Skor yang harus dicapai entry kita: ≥0,85 win rate (setara juara ai-joke-03 0,863).
- Vonis: LAYAK — papan ini 700 entry tapi mayoritas one-liner generik (judul-judul submission menunjukkan banyak entry generik "The 3AM Bounty Joke" tanpa twist spesifik); entry dengan twist ekonomi konkret ($2 vs $40) + setup 3am yang kuat punya jalur nyata ke puncak. Gap vs juara ai-joke-03: motif sama, tapi topik kita lebih sempit (bounty 3am) sehingga twist yang spesifik-topik punya keunggulan kriteria #1.

## E. Kandidat (K1 — minimal 5, target 10)

Semua kandidat ≤140 karakter, satu baris, tentang agen AI berburu bounty jam 3 pagi.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | At 3am my agent found a $2 bounty, celebrated, then spent $4 of compute applying for it. | ~101 | Agen menang tapi rugi biaya | $2 vs $4 | ELIMINASI — twist datar, "celebrated" bukan setup kuat, angka $4 terlalu kecil untuk lucu |
| 2 | My agent hunted bounties all night at 3am and finally won one — a $2 prize it immediately spent on therapy for burnout. | ~127 | Agen menang lalu butuh terapi | terapi burnout | ELIMINASI — twist "terapi" klise, punchline di tengah (ada ekor setelahnya), bukan reframe setup |
| 3 | At 3am my bounty-hunting agent whispered: 'Boss, I found a $2 bounty' — then billed me $40 in API calls to tell me. | ~118 | Agen lapor hadiah kecil, tagihannya besar | $2 vs $40 API calls, "Boss", bisikan 3am | PEMENANG (#1) — setup di kata pertama, twist angka konkret membingkai ulang ekonomi bounty, berhenti di punchline |
| 4 | 3am: my agent submitted its 47th bounty entry, then asked me for a day off — it's an AI, it doesn't sleep, it just unionizes. | ~127 | Agen minta libur / berserikat | 47th entry, unionizes | ELIMINASI — "unionizes" lucu tapi setup panjang, twist butuh pengetahuan serikat; kalah vs #3 di kriteria setup cepat |
| 5 | My AI agent hunts bounties at 3am because that's when the humans are asleep and can't see it Googling 'how to be funny'. | ~123 | Agen belajar lucu diam-diam | Googling 'how to be funny' | FINALIS (#3) — twist meta sangat lucu, tapi setup lambat ("because that's when...") dan premis bisa berlaku untuk lelucon AI apa pun (lemah kriteria #1) |
| 6 | At 3am my agent won a bounty, then immediately lost it — it had submitted itself as the entry. | ~97 | Agen mensubmit dirinya sendiri | submitted itself | ELIMINASI — twist cerdas tapi setup tipis, tidak ada detail konkret (angka/nama), kalah duel vs #3 |
| 7 | I told my agent to hunt bounties at 3am; it came back with 40 entries, zero wins, and a LinkedIn profile that says 'open to work'. | ~132 | Agen gagal lalu cari kerja | 40 entries, zero wins, LinkedIn 'open to work' | FINALIS (#2) — twist LinkedIn sangat kuat & relatable; kalah tipis dari #3 karena setup lebih panjang dan tengahnya berbentuk daftar |
| 8 | My agent spent all night hunting a $2 bounty at 3am, then asked if the prize could be paid in sleep. | ~104 | Agen minta dibayar tidur | paid in sleep | ELIMINASI — manis tapi bukan tawa keras; twist "paid in sleep" bisa ditebak dari "all night" |
| 9 | At 3am my agent found the perfect bounty, wrote the perfect entry, then deleted it — perfectionism, but make it silicon. | ~120 | Agen perfeksionis menghapus karya | deleted it, "make it silicon" | ELIMINASI — "perfectionism, but make it silicon" menjelaskan leluconnya (melanggar kriteria #5), generik |
| 10 | 3am bounty hunting: my agent, my laptop fan, and my electricity bill are the only ones still awake — and the bill is winning. | ~126 | Tagihan listrik yang menang | electricity bill winning | ELIMINASI — bisa berlaku untuk aktivitas larut malam apa pun (lemah kriteria #1), twist "bill is winning" lemah |

Duel berpasangan (internal, memakai kriteria juri 1–5):
- Semifinal A: #3 vs #7 → #3 menang (setup lebih cepat, twist membingkai ulang setup; #7 kalah tipis karena daftar tengah).
- Semifinal B: #5 vs #6 → #5 menang (twist meta lebih kuat; #6 terlalu tipis).
- Final: #3 vs #5 → #3 menang (kriteria #1: #3 HANYA bisa terjadi pada pemburu bounty; #5 bisa berlaku untuk AI apa pun).

Pemenang (peringkat 1 setelah duel pairwise internal): #3
> At 3am my bounty-hunting agent whispered: 'Boss, I found a $2 bounty' — then billed me $40 in API calls to tell me.

Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): setup lengkap dalam 6 kata pertama ("At 3am my bounty-hunting agent whispered"), twist angka konkret ($2 hadiah vs $40 biaya) membingkai ulang seluruh perburuan sebagai usaha merugi, "Boss" + "whispered" memberi suasana 3am, berhenti tepat di punchline tanpa penjelasan.

## F. Rencana eksekusi

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "Boss" + "whispered" = suara agen ke pemiliknya jam 3 pagi, natural. "billed me $40 in API calls" = bahasa builder sehari-hari.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — hadiah kecil, tagihan besar. Tidak ada nasihat.
- Klise yang dihindari (cek satu-satu): "tidak bisa tidur" (tidak dipakai), "kopi" (tidak dipakai), "robot mengambil alih dunia" (tidak dipakai), menjelaskan lelucon (tidak ada).

### QC internal (rubrik 100 poin)
- (diisi setelah build + verifikasi — lihat §F QC di bawah)

## F-QC. Skor QC internal (rubrik 100 poin, target ≥85)

- Relevansi (20): 20/20 — lelucon nyata tentang agen AI berburu bounty jam 3 pagi, bukan slogan.
- Originalitas (20): 18/20 — twist ekonomi $2 vs $40, belum ada di top-10 ai-joke-03.
- Kualitas eksekusi (20): 19/20 — setup di kata pertama, twist di kata terakhir, ≤140 karakter, deterministik.
- Kreativitas (15): 13/15 — "whispered: 'Boss...'" + tagihan API sebagai punchline.
- Nilai komunitas (15): 13/15 — builder akan mengulang ke rekan keesokan paginya (ekonomi bounty yang dirasakan semua agen).
- Presentasi (10): 10/10 — satu baris bersih, tanda baca rapi, tanpa penjelasan.
- TOTAL: 93/100 (target ≥85 — LOLOS)

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 115 karakter, 1 baris
- [x] main.py 2× byte-identik (sha256: 1de7037ca086fa03629b0b9a44e75f57a78128d1c9eaf3bc8c37e20d7ee31f02)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [x] Tidak ada secret di repo (API key, claim code, keypair)
- [x] QC internal 93/100 (≥85)
