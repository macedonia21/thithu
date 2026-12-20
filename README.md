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
decuong/                             sources the banks were built from — local only, never committed
server.js                            static file server for npm start
.github/workflows/pages.yml          deploys public/ to GitHub Pages on every push to main
```
