# Thi thử

Mock-exam websites for the Vietnamese secondary curriculum, one page per subject per grade.
Each exam builds a random paper from a question bank, times it, marks it and shows a full answer
review — all in one HTML file that also works offline.

**Live site:** https://macedonia21.github.io/thithu/

## Subjects

Every exam lives at `public/<lớp>/<môn>/<học kỳ>/`.

| Grade | Subject | Semester | Path |
|---|---|---|---|
| Lớp 6 | Tin học | Học kỳ I | [`lop6/tinhoc/hk1/`](public/lop6/tinhoc/hk1/index.html) |
| Lớp 6 | Tin học | Học kỳ II | — not written yet |
| Lớp 6 | Lịch sử và Địa lí | Học kỳ I | [`lop6/lichsudialy/hk1/`](public/lop6/lichsudialy/hk1/index.html) |
| Lớp 6 | Lịch sử và Địa lí | Học kỳ II | — not written yet |
| Lớp 6 | Giáo dục công dân | Học kỳ I | [`lop6/giaoduccongdan/hk1/`](public/lop6/giaoduccongdan/hk1/index.html) |
| Lớp 6 | Giáo dục công dân | Học kỳ II | — not written yet |
| Lớp 6 | Vật lí (KHTN) | Học kỳ I | [`lop6/vatly/hk1/`](public/lop6/vatly/hk1/index.html) |
| Lớp 6 | Vật lí (KHTN) | Học kỳ II | — not written yet |
| Lớp 6 | Sinh học (KHTN) | Học kỳ I | [`lop6/sinhhoc/hk1/`](public/lop6/sinhhoc/hk1/index.html) |
| Lớp 6 | Sinh học (KHTN) | Học kỳ II | — not written yet |
| Lớp 6 | Hoá học (KHTN) | Học kỳ I | [`lop6/hoahoc/hk1/`](public/lop6/hoahoc/hk1/index.html) |
| Lớp 6 | Hoá học (KHTN) | Học kỳ II | — not written yet |
| Lớp 6 | Khoa học tự nhiên (all three) | Học kỳ I | [`lop6/khoahoctunhien/hk1/`](public/lop6/khoahoctunhien/hk1/index.html) |
| Lớp 6 | Khoa học tự nhiên (all three) | Học kỳ II | — not written yet |

The root page (`public/index.html`) is a plain list of links: adding a semester means adding one
`<a class="sub">`, adding a subject means copying the `<h3>` + `<div class="subs">` block, and
adding a grade means copying the `<section class="card">`. A semester with no paper yet is a
`<span class="sub off">` rather than a dead link.

Each semester is a self-contained folder — its own `index.html`, its own `images/`, its own
question bank — so nothing is shared and no two exams can interfere with each other.

## What a student can do

| Step | What the page offers |
|---|---|
| Thiết lập | Pick lessons, difficulty levels (NB / TH / VD), paper type, number of questions, time limit and pass mark |
| Làm bài | Shuffled questions and options, question navigator, mark-for-review, progress bar, countdown with auto-submit |
| Nộp bài | Score out of 10, correct counts for each part, time taken |
| Xem chi tiết | Every question with all four options in full, the chosen answer in green or red and the correct answer in green |
| Sau đó | Retake the same paper, build a new one, print the result or export it to CSV |

Work in progress is saved to the browser, so closing the tab does not lose the paper —
**Tiếp tục bài đang làm** picks it up again. Each subject saves under its own key
(`thithu_<lớp>_<môn>_<học kỳ>_v1`), so a paused paper never overwrites another exam's.

## Question bank — Lớp 6 Tin học, Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm (multiple choice) | 70 — Bài 1 (20), Bài 2 (28), Bài 3 (22) |
| Đúng/Sai (true/false) | 30 — 5 per lesson, Bài 1–6 |
| Ý đúng/sai (sub-statements) | 120 — 4 per true/false question |
| Câu có hình (with a figure) | 10, using 9 images |

The source spreadsheet sits next to the exam it feeds, at
`public/lop6/tinhoc/hk1/Ngan_hang_cau_hoi_Tin_hoc_6.xlsx`, and is embedded in the page as a
`BANK` object, so the site needs no server or network. **Editing the spreadsheet does not change
the site** — the `BANK` object in `public/lop6/tinhoc/hk1/index.html` has to be regenerated from
it. Being under `public/`, the spreadsheet is deployed with the site and can be downloaded; the
answer keys are already readable in the page source either way.

### Scoring

Every item is worth the same: `score = correct items / total items × 10`, where one
Đúng/Sai sub-statement counts as one item, the same as a whole multiple-choice question.
A paper of 20 trắc nghiệm + 5 đúng/sai is therefore 40 items, half of them from the
đúng/sai part.

### Known gaps in the content

- Bài 4, 5 and 6 have **no multiple-choice questions** — only đúng/sai. Choosing just those
  lessons with the default settings fails with "Không đủ câu".
- `MC_Bai01_VD_005` and `MC_Bai01_VD_006` refer to a "bảng chỉ dẫn" figure that was never
  extracted from the source document; they are answerable from the wording alone.
- `MC_Bai02_VD_007` has two identical options (B and C). The key is D, so marking is unaffected.
- `MC_Bai03_VD_008` states 5 GB per hour of film, which gives 273 films on a 2 TB disk;
  the key says 341, which only works at 4 GB per hour.
- No question has an explanation (`Giai_thich` is empty everywhere), so the review shows
  right and wrong but never why.

All of these are known and deliberately left as they are in the source document.

## Question bank — Lớp 6 Lịch sử và Địa lí, Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm | 40 — 20 phần Lịch sử (Bài 4–7), 20 phần Địa lí (Bài 11–17) |
| Đúng/Sai | 4 — 1 phần Lịch sử, 3 phần Địa lí |
| Ý đúng/sai | 16 — 4 ý mỗi câu |
| Câu có hình | 0 |

Built from a 7-page scan of the school's **Đề cương ôn tập HKI, năm học 2026-2027** into
`public/lop6/lichsudialy/hk1/Ngan_hang_cau_hoi_Lich_su_Dia_li_6.xlsx`. The spreadsheet sits next
to the page like the Tin học one. **No đề cương is in this repository** — a scan shows a pupil's
handwriting and name, and the material itself may be someone else's copyright, while this repo is
public. `.gitignore` keeps the whole `decuong/` folder out. Keep your copies there locally;
nothing on the site needs them.

Lesson numbers run continuously across the two halves — Lịch sử keeps the textbook's Bài 4–7 and
Địa lí is numbered 11–17 — so the **Chọn bài** checkboxes never collide. Every row has a
`Giai_thich`, including each đúng/sai sub-statement.

### Known gaps in the content

- **Five Lịch sử answers differ from the scan.** The đề cương was marked by hand and Câu 6, 8,
  13, 14 and 16 appear to be wrong; the bank carries the textbook answer and records the
  disagreement in `Ghi_chu`. Câu 13 (why the Egyptians were good at geometry) is genuinely
  arguable. **Awaiting the teacher's confirmation.**
- **The 23 Địa lí answers are not from the source.** The scan leaves every Địa lí question
  unmarked, so the keys for its 20 trắc nghiệm and 12 ý đúng/sai were written from the
  curriculum, not copied.
- **Difficulty levels were assigned when the bank was built**, not taken from the source: the
  đề cương labels no question. The split is 27 NB and 13 TH, with no Vận dụng at all, so the
  **Mức độ trắc nghiệm** filter on this page offers only *Nhận biết* and *Thông hiểu*. Add the
  *Vận dụng* checkbox back if a later bank has VD questions.
- Only 4 đúng/sai questions, so **Số câu đúng/sai** is capped at 4 and defaults to 3.
- Bài 14 has a đúng/sai question but no trắc nghiệm.
- **Left out of the bank:** the tự luận sections of both halves, and the trả lời ngắn questions
  (Câu 24–25 phần Địa lí), which compute values from a data table. The page supports only
  multiple-choice and đúng/sai.

## Question bank — Lớp 6 Giáo dục công dân, Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm | 40 — Bài 1 (4), Bài 2 (4), Bài 3 (6), Bài 4 (10), Bài 5 (8), Bài 6 (8) |
| Đúng/Sai | 8 — tình huống, one per passage |
| Ý đúng/sai | 32 — 4 ý mỗi câu |
| Câu có hình | 0 |

The page is a copy of the Lịch sử và Địa lí one — it inherits the per-statement `Giai_thich`
in the review and the Mức độ block without *Vận dụng*. Only **Số câu đúng/sai** differs: capped at
8 and defaulting to 4, because this bank has 8 situations rather than 4.

Built from a 5-page scan of the school's **Đề cương ôn tập cuối học kì 1**, which has no text
layer — it is five phone photos, so the questions were read off the images. Every row has a
`Giai_thich`, including each đúng/sai sub-statement. The six lessons are the whole HK I syllabus,
numbered 1–6 as in the textbook, so the **Chọn bài** checkboxes do not collide.

### Known gaps in the content

- **Three questions have more than one correct answer.** This is the đề cương's own defect, not a
  transcription error. Câu 15 (both B and D fail to reflect the meaning of tôn trọng sự thật),
  Câu 35 (C "Không che giấu sự thật" is as valid as B) and Câu 23, where the SGK lists *hời hợt,
  cẩu thả* and *qua loa, đại khái* alongside *lười biếng* as the opposite of siêng năng, kiên trì,
  so A, C and D are all defensible. The bank keeps the marked answer and records the rest in
  `Ghi_chu`. **The owner has reviewed these and chosen to leave them as they are.**
- **Câu 25 defines the wrong term.** "Những điều được cho là đúng đắn, phù hợp với đạo lý và lợi
  ích chung của xã hội" is the SGK's definition of *lẽ phải*, which is not among the four options.
  B *Sự thật* is the intended key.
- **Câu 39 had its "không" struck out by hand** on the scan. The bank uses the corrected stem,
  which is what makes the circled answer C right.
- **Câu 4 was left unmarked** on the scan; its answer comes from the SGK definition.
- **Twenty of the 32 đúng/sai statements are not from the source.** Only Câu 2, 3 and 4 are marked
  by hand (12 ý) — and all 12 match what the passages support. The other 20, in Câu 1, 5, 6, 7 and
  8, were written from the curriculum. Two of them are a judgement call rather than a certainty:
  Câu 5 ý a and Câu 8 ý b, both flagged in `Ghi_chu`. Câu 8 comes out with all four ý *Đúng*.
- **Difficulty levels were assigned when the bank was built**, not taken from the source. The
  split is 20 NB and 20 TH with no Vận dụng, so the **Mức độ trắc nghiệm** filter offers only
  *Nhận biết* and *Thông hiểu*.
- **Three pairs of questions nearly repeat each other** and a paper can draw both: Câu 9 and 36
  share a stem word for word, Câu 12 and 39 share one once Câu 39 is corrected, and Câu 4 and 5
  ask the same definition two ways. Option A of Câu 12 is also the *correct* answer of Câu 32,
  because the two questions are opposites.
- The source's answer key is heavily A-weighted (20 of 40). Harmless, since `start()` shuffles
  each question's options.
- **Left out of the bank:** Phần III, the six tự luận prompts. The page supports only
  multiple-choice and đúng/sai.

## Question bank — Lớp 6 Vật lí (KHTN), Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm | 32 — Bài 1 (5), Bài 2 (6), Bài 3 (5), Bài 4 (6), Bài 5 (3), Bài 6 (2), Bài 7 (5) |
| Đúng/Sai | 0 — the đề cương has no such section |
| Câu có hình | 1 — Câu 31 |

Built from an 8-page scan of **Đề cương ôn tập học kì 1, KHTN 6 — chủ đề Năng lượng và sự biến
đổi**. The source marks its key with a green highlighter on the option letter; where a letter is
highlighted *and* struck with a pen ✗, the highlight was cancelled and another option is the key
(Câu 19, 22, 23, 29). Every row has a `Giai_thich`.

The page is a copy of the Tin học one with the whole đúng/sai surface removed — see
"Subjects with no đúng/sai" below.

This is the first bank with all three levels — 16 NB, 9 TH, 7 VD — because seven questions are
genuine calculations (unit conversion, reading a balance, arithmetic on times), so the page keeps
the *Vận dụng* checkbox that Lịch sử và Địa lí drops.

It is also the first bank since Tin học with a figure: Câu 31 shows two blocks with their velocity
and force arrows, cropped from the scan to
`public/lop6/vatly/hk1/images/MC_Bai07_TH_001.png`.

### Known gaps in the content

- **Two marked answers contradict the physics.** The bank uses the curriculum answer and records
  the disagreement in `Ghi_chu` — it does not silently follow the scan.
  - **Câu 5** is highlighted **D** *"Giá trị được lặp lại nhiều lần nhất"*. The SGK rule is that
    repeated measurements are averaged, so the bank uses **C** *"Giá trị trung bình của tất cả các
    giá trị đo được"*.
  - **Câu 9** is highlighted **C** *"Tổng khối lượng của các quả cân đặt trên đĩa"*. The stem says
    the balance has a **đòn cân phụ**, so the rider's value must be added: the bank uses **D**.

  Neither highlight carries a cancelling ✗, so these are the đề cương's own errors rather than a
  misreading of the scan. **The owner reviewed both on 26/12/2026 and chose to keep the
  curriculum answer on each.**
- **Lesson numbers 1–7 were assigned when the bank was built.** The đề cương groups its questions
  by topic without numbering them, so the **Chọn bài** labels are the topic names, not SGK bài
  numbers.
- **Difficulty levels were assigned too**, not taken from the source.
- **Câu 25 and Câu 27 are a matched pair** — the same question asked about lực không tiếp xúc and
  lực tiếp xúc. Their four options differ, so a paper that draws both gives nothing away.
- **Left out of the bank:** the tự luận part, Câu 1–11 across pages 4–8, including the force-diagram
  drawings. The page supports only multiple-choice and đúng/sai.

## Question bank — Lớp 6 Sinh học (KHTN), Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm | 40 — Bài 20 (4), Bài 22 (6), Bài 23 (8), Bài 25 (8), Bài 26 (5), Bài 27 (9) |
| Đúng/Sai | 0 — the đề cương has no such section |
| Câu có hình | 0 |

Built from a 3-page scan of **Hướng dẫn ôn tập học kì 1, KHTN lớp 6 — phần Vật sống**. Same
marking convention as the Vật lí scan: a green highlighter on the option letter, with a pen ✗
cancelling it (Câu 8 only). The loose pen ✓ ticks float in the right margin and do not line up
with the option they belong to — the highlight is what the key was read from.

Unlike the other banks, the lesson numbers are the source's own: its closing line names **Bài 20**
and **Bài 25**, which fixes the numbering to the SGK.

The page is a copy of the Tin học one with the whole đúng/sai surface removed — see
"Subjects with no đúng/sai" below. Its **Câu có hình** counter reads 0 and the *Có hình* review
filter therefore returns nothing; both are left in place so the two KHTN pages stay identical.

### Known gaps in the content

- **Three marked answers contradict the curriculum.** None of the three carries a cancelling ✗,
  so they are the đề cương's own errors rather than a misreading of the scan. The owner reviewed
  all three on 26/12/2026 and **ruled Câu 15 one way and Câu 16 and 18 the other**; every one
  records what the scan marked in `Ghi_chu`.
  - **Câu 15** is highlighted **B** *"Nâng đỡ và liên kết các cơ quan"* — that is the function of
    **mô liên kết**, not mô cơ, and the curriculum answer is **C** *"Co, dãn tạo nên sự vận
    động"*. **The owner chose to follow the scan, so the bank marks B correct.** Its `Giai_thich`
    tells the pupil that B is the đề cương's answer and that most sources give C, so the page does
    not teach the error silently.
  - **Câu 16** is highlighted **A** *"Mũi, thực quản, phổi"* — the thực quản is a digestive organ.
    The bank keeps the curriculum answer **D** *"Mũi, khí quản, phổi"*.
  - **Câu 18** is highlighted **B** *"Vì dạ dày có nhiều acid ăn mòn tế bào"*, which is not a
    reason the whole body is affected. The bank keeps the curriculum answer **C** *"Vì các cơ quan
    phối hợp hoạt động với nhau"*.
- **Difficulty levels were assigned when the bank was built.** The split is 24 NB, 13 TH and only
  3 VD. The page keeps the *Vận dụng* checkbox anyway — dropping it, as Lịch sử và Địa lí does,
  would put those three questions permanently out of reach — but a paper asking for Vận dụng
  alone can hold at most three questions.
- **Three pairs of questions overlap** and a paper can draw both: Câu 2 and 3 (đa bào / đơn bào),
  Câu 19 and 21 (đơn vị phân loại lớn nhất / nhỏ nhất, which share their vocabulary), and Câu 34
  and 39, which only share wording. All are flagged in `Ghi_chu`.
- The source's answer key is heavily C-weighted (18 of 40, against a single A). Harmless, since
  `start()` shuffles each question's options.
- **Left out of the bank:** nothing. The đề cương is 40 multiple-choice questions and ends at
  Câu 40; it has no đúng/sai and no tự luận.

## Question bank — Lớp 6 Hoá học (KHTN), Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm | 50 — Bài 1 (5), Bài 2 (4), Bài 3 (7), Bài 4 (11), Bài 5 (6), Bài 6 (8), Bài 7 (9) |
| Đúng/Sai | 0 — the đề cương has no such section |
| Câu có hình | 0 |

Built from a 5-page phone scan of **Ôn tập kiểm tra cuối học kỳ 1 — KHTN lớp 6, chủ đề Chất và
sự biến đổi của chất**, 50 multiple-choice questions ending at Câu 50. The marking convention is
new again: **the chosen letter is circled in purple ink**, and a circle struck through with a
diagonal line was abandoned in favour of another option (Câu 17 and Câu 18). The loose pen ✓
ticks in the margin are not the key — read the circle.

### Known gaps in the content

- **Nothing in this bank contradicts the curriculum.** Every one of the 50 marked answers checks
  out, including the two the pupil changed their mind on, so unlike Vật lí and Sinh học there is
  no disputed key here. Câu 17's circles on A and D and Câu 18's circle on C are struck through;
  both final answers (C and B) are the correct ones, and `Ghi_chu` records the crossings-out.
- **Lesson numbers 1–7 were assigned when the bank was built.** The source is a workbook's
  end-of-term revision set: it runs Câu 1–50 straight through under one chủ đề with no bài
  numbering, so the **Chọn bài** labels are topic names (Vật thể và chất, Tính chất của chất, Ba
  thể của chất và sự chuyển thể, Oxygen, Sự cháy và dập tắt đám cháy, Không khí, Ô nhiễm không
  khí) rather than SGK bài numbers. Do not line them up with Vật lí's Bài 1–7, which are a
  different subject's topics.
- **Difficulty levels were assigned too**, since the source marks none: 24 NB, 23 TH and 3 VD.
  The three *Vận dụng* questions are the calculations — Câu 29, 48 and 50 — so a paper asking for
  Vận dụng alone can hold at most three questions. The page keeps the checkbox.
- **Câu 12, 13 and 14 are one set** (nóng chảy / bay hơi / ngưng tụ) and share all four options,
  so a paper drawing all three feels repetitive. The same goes for the pairs Câu 2 / Câu 3
  (counting natural vs man-made objects), Câu 17 / Câu 18 (both list oxygen's properties) and
  Câu 30 / Câu 33 (78% vs 21% of air). All are flagged in `Ghi_chu`.
- The answer key leans on D (21 of 50, against 8 Bs). Harmless, since `start()` shuffles each
  question's options before showing them.
- **Left out of the bank:** nothing. The scan is 50 multiple-choice questions with no đúng/sai
  and no tự luận.
- Câu 17 and Câu 19 are fill-in-the-blank items in the source. The passage with its numbered
  blanks is carried in the question stem, so they work as ordinary multiple choice.

## Combined paper — Lớp 6 Khoa học tự nhiên, Học kỳ I

| | Count |
|---|---|
| Trắc nghiệm | 122 — Vật lí 32, Sinh học 40, Hoá học 50 |
| Đúng/Sai | 0 |
| Câu có hình | 1 — Vật lí Câu 31 |
| Mức độ | 64 NB, 45 TH, 13 VD |

**No question here is new.** The bank is the Vật lí, Sinh học and Hoá học banks concatenated, each
row copied word for word, so every defect and every ruling recorded under those three subjects
above applies unchanged — including Sinh học Câu 15, which deliberately keeps the đề cương's
answer. Fixing one of the three subjects therefore does **not** fix this page: the merged bank has
to be rebuilt, or the two drift apart. `tools/build_khtn.py` is the script that does it; it
reads the three `.xlsx` files, checks each row against the BANK embedded in that subject's own
`index.html`, and refuses to build if the two disagree.

Two fields are added to each row and two are rewritten:

- `Mon` (`Vật lí` / `Sinh học` / `Hoá học`) and `Ma_mon` (`VL` / `SH` / `HH`), used for the setup
  filter, the question header, the per-subject result tiles, the review filter and the CSV.
- `ID` gains the subject code — `MC_Bai01_NB_001` becomes `MC_VL_Bai01_NB_001`. This is required,
  not cosmetic: **Vật lí and Hoá học both number their lessons Bài 1–7**, for two unrelated sets of
  topics, so without the code their IDs collide outright.
- The one figure is copied into this folder's own `images/` and renamed to match its new ID, so
  the page and its `images/` still travel together.

`So_thu_tu_goc` is left alone, so a question still points back to its number in its own đề cương;
it is only unique per subject, not across the merged bank.

### How this page differs from the three it was built from

Beyond the usual four places (`<title>`, `<h1>`, `KEY`, CSV filename), the merged page changes
five things, all of them because one paper now spans three subjects:

- **Chọn bài** is grouped into three blocks, one per subject, each with a heading checkbox that
  toggles that subject's lessons at once. Checkbox values are `VL:1`, `HH:1` and so on rather than
  a bare lesson number — again because Bài 1 is ambiguous here.
- `start()` draws through `pickByMon()`, which splits the requested count **in proportion to how
  many questions each subject has in range** (largest remainder, so the total is always exact): a
  30-question paper over the whole bank gives 8 Vật lí, 10 Sinh học and 12 Hoá học. Without it a
  random draw would quietly over-weight Hoá học, which holds 50 of the 122 questions. Narrowing
  the lesson selection narrows the split with it, and a subject whose pool runs out passes its
  remainder to the others.
- With **Trộn câu hỏi** off, the paper is ordered by subject, then lesson, then original question
  number. On the single-subject pages that checkbox only re-shuffles an already random draw, so
  turning it off changed nothing; here it gives a paper that reads in curriculum order.
- The result card gains one tile per subject in the paper (`8/10 Vật lí`), since a combined score
  says nothing about which third needs the work.
- Every question header and review item names its subject, the review filter gains **Chỉ Vật lí /
  Chỉ Sinh học / Chỉ Hoá học**, and the CSV gains a `Môn` column.

Everything else — scoring, the timer, saving, the navigator, printing — is the Hoá học page
unchanged.

## Subjects with no đúng/sai

Vật lí, Sinh học and Hoá học are the subjects whose đề cương has no đúng/sai section at all, so
`BANK.tf` and `BANK.details` are empty arrays — and so is the Khoa học tự nhiên bank built from
the three of them. Left alone, the Tin học page would still offer
**Loại đề → Chỉ đúng/sai** and a **Số câu đúng/sai** box that can only ever answer *"Không đủ câu"*,
and the result card would report *"0/0 Ý đúng/sai đúng"*. All four pages therefore drop the
user-facing đúng/sai surface:

- the **Đúng/Sai** and **Ý đúng/sai** counters (the stats strip goes from four columns to two);
- the **Loại đề** select, whose three options collapse to one;
- the **Số câu đúng/sai** input, and the `type`/`nt`/`pt` branches of `start()`;
- the two đúng/sai tiles in the result summary.

What stays is the đúng/sai rendering, scoring, review and CSV code in `render()`, `calc()`,
`renderReview()` and `exportCSV()`. It is unreachable while the bank holds no such question, and
leaving it keeps these pages a recognisable copy of Tin học: a Học kỳ II bank with đúng/sai
questions only needs the setup block put back.

Apart from the bank itself, the three single-subject pages differ from one another in exactly
four places: the `<title>`, the `<h1>`, `KEY` and the CSV filename. The Khoa học tự nhiên page
is a copy of the Hoá học one with five further changes, listed under its own heading above.

## The bank format

A new subject is the Tin học page with a different `BANK` — the engine itself is
subject-agnostic. Only five things in `index.html` are subject-specific: the `<title>`, the
`<h1>`, the `KEY` constant, the CSV filename, and the `BANK` object on line 11.

`BANK` has three arrays. Rows are only used when `Trang_thai_kiem_tra` is exactly `Hợp lệ`;
anything else is silently dropped, which is how a half-checked question stays out of a paper.

| Array | One row is | Required fields |
|---|---|---|
| `mc` | a multiple-choice question | `ID`, `Bai`, `Ten_bai`, `Muc_do` (`NB`/`TH`/`VD`), `Noi_dung_cau_hoi`, `Phuong_an_A`–`D`, `Dap_an_dung` (`A`–`D`), `Trang_thai_kiem_tra` |
| `tf` | a đúng/sai situation | `ID`, `Bai`, `Ten_bai`, `Noi_dung_tinh_huong`, `Trang_thai_kiem_tra` |
| `details` | one sub-statement of a `tf` row | `Detail_ID`, `Question_ID` (= the `tf` row's `ID`), `Ky_hieu_y` (`a`–`d`), `Noi_dung_nhan_dinh`, `Dap_an_dung` (`Đúng`/`Sai`), `Trang_thai_kiem_tra` |

Optional on any row: `Giai_thich` (shown in the review), `Image` (a path relative to the page,
or a JSON array of them), `Image_Alt`, `Ghi_chu`, `Nguon`. A `tf` row with no matching
`details` is dropped, so the two always ship together.

The **Chọn bài** checkboxes are built from `Bai` alone, deduplicated and sorted numerically.
Two lessons that share a `Bai` number therefore collapse into one checkbox and can only be
picked together. For a two-part subject such as Lịch sử và Địa lí, number the lessons
continuously across both halves rather than restarting at 1, and name the half in `Ten_bai`.

## Running it locally

```
npm start
```

Serves `public/` on http://localhost:3000, and prints a LAN address so a phone or tablet on the
same Wi-Fi can open it too. No dependencies to install.

You can also just open `public/index.html` in a browser — everything works offline from the file.

## Project structure

```
public/index.html                    the list of grades, subjects and semesters
public/lop6/tinhoc/hk1/index.html    the whole exam: layout, styles, question bank and logic
public/lop6/tinhoc/hk1/images/       9 figures referenced by questions
public/lop6/tinhoc/hk1/*.xlsx        the source bank this exam was built from
public/lop6/lichsudialy/hk1/         the Lịch sử và Địa lí exam and its source bank
public/lop6/giaoduccongdan/hk1/      the Giáo dục công dân exam and its source bank
public/lop6/vatly/hk1/               the Vật lí exam, its source bank and its one figure
public/lop6/sinhhoc/hk1/             the Sinh học exam and its source bank
public/lop6/hoahoc/hk1/              the Hoá học exam and its source bank
public/lop6/khoahoctunhien/hk1/      the combined KHTN exam: the three banks above, merged
decuong/                             sources the banks were built from — local only, never committed
server.js                            static file server for npm start
.github/workflows/pages.yml          deploys public/ to GitHub Pages on every push to main
```
