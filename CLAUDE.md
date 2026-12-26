# Thi thử (thithu) — working notes

Static mock-exam site served from `public/`, deployed to GitHub Pages
(https://macedonia21.github.io/thithu/) by `.github/workflows/pages.yml` on every push to `main`.
`npm start` serves it locally (also on the LAN); `npm test` runs `node --test`.

## Working with the owner
- Reply in **Vietnamese** when the owner writes Vietnamese.
- **Commit** finished work, but **ask before pushing** (pushing publishes the live site).
- Verify in the browser before reporting done: start a paper, answer it, submit, open
  **Xem chi tiết**; check light and dark theme and phone width (375px); nothing may overflow.

## Layout
- `public/index.html` is a plain list of links — no build step, no shared JS. One
  `<a class="sub">` per semester, one `<h3>` + `<div class="subs">` per subject, one
  `<section class="card">` per grade. Links must point at `.../index.html`, never at the folder —
  under `file://` a folder link only lists the files. A semester with no paper yet is a
  `<span class="sub off">`, not a dead link.
- Every exam is a self-contained folder `public/<lớp>/<môn>/<học kỳ>/` holding its own
  `index.html`, its own `images/` and its own question bank. Nothing is shared, so adding Toán,
  Lớp 7 or HK II cannot break what is already there. Currently: `public/lop6/tinhoc/hk1/`,
  `public/lop6/lichsudialy/hk1/`, `public/lop6/giaoduccongdan/hk1/`, `public/lop6/vatly/hk1/`,
  `public/lop6/sinhhoc/hk1/`, `public/lop6/hoahoc/hk1/` and
  `public/lop6/khoahoctunhien/hk1/`.
  A new subject is a copy of an existing page with five things
  changed: the `<title>`, the `<h1>`, `KEY`, the CSV filename and the `BANK` object — see
  "The bank format" in `README.md`.
- Giáo dục công dân is a copy of **Lịch sử và Địa lí**, not of Tin học, so it inherits both
  divergences below; its only further change is `tfCount` capped at 8 (default 4), since its bank
  has 8 đúng/sai situations. Copy from the page whose bank looks most like the new one.
- **Vật lí, Sinh học and Hoá học are all copies of Tin học with the đúng/sai interface cut out**,
  because their banks have no such question (`BANK.tf` is `[]`). Cut out: the Đúng/Sai and Ý đúng/sai
  counters (stats strip drops to 2 columns), the whole **Loại đề** select, the **Số câu đúng/sai**
  input, the `type`/`nt`/`pt` branches of `start()`, and the two đúng/sai tiles in the result
  summary. **Left in on purpose:** the đúng/sai code in `render()`, `calc()`, `renderReview()` and
  `exportCSV()` — dead while the bank has none, but it keeps the pages a readable copy of Tin học.
  Apart from that the three differ only in the usual five places. All keep the *Vận dụng*
  checkbox: Vật lí has 7 VD, Sinh học 3, Hoá học 3.
- **Khoa học tự nhiên is not a subject with a đề cương of its own** — it is the Vật lí, Sinh học
  and Hoá học banks concatenated (32 + 40 + 50 = 122 câu), every row copied word for word, and
  the page is a copy of **Hoá học**. So **a fix to one of those three banks does not reach it**:
  rerun `python -I -X utf8 tools/build_khtn.py` from the repo root, which rebuilds both the
  merged `.xlsx` and the page and refuses to build if a subject's `.xlsx` and its own page's
  `BANK` disagree. Never hand-edit `public/lop6/khoahoctunhien/hk1/`. Two fields are added,
  `Mon` and `Ma_mon` (`VL`/`SH`/`HH`), and `ID` gains the subject code (`MC_VL_Bai01_NB_001`)
  because **Vật lí and Hoá học both number their lessons Bài 1–7** for unrelated topics —
  without it the IDs collide and the lesson filter is ambiguous. `So_thu_tu_goc` stays the
  number in that subject's own đề cương, so it is unique only per subject. Beyond the usual
  five places the page changes five things: lesson checkboxes grouped per subject with a
  heading toggle and `VL:1`-style values, `pickByMon()` splitting the requested count in
  proportion to each subject's pool, an ordered paper when *Trộn câu hỏi* is off, one result
  tile per subject, and the subject shown on each question, in the review filter and in the CSV.
  Vật lí's one figure is copied into its `images/` and renamed to the new ID. README.md spells
  all of this out under "Combined paper".
- The pages are **no longer identical**. Lịch sử và Địa lí renders `Giai_thich` for each
  đúng/sai sub-statement in the review, caps `tfCount` at 4 because its bank is small, and drops
  the *Vận dụng* checkbox because its bank has no VD question — a filter that can only fail.
  Tin học has sub-statement explanations nowhere and VD questions everywhere, so none of this
  was ported. Check a bank's own `Muc_do` spread before copying the Mức độ block to a new page.
- All of github.io is **one origin**, so every exam shares one `localStorage`. Each page must use
  its own key, `thithu_<lớp>_<môn>_<học kỳ>_v1`, or exams overwrite each other's saved papers.

## How an exam page is put together
- Everything is in the subject's `index.html`: one `<style>`, the `BANK` object, then the logic.
  It is written as long minified-looking lines on purpose — keep that style when editing.
- Three sections (`#setup`, `#exam`, `#result`) are shown one at a time by toggling `.hidden`.
- `BANK.mc` (70 questions), `BANK.tf` (30 situations) and `BANK.details` (120 sub-statements,
  joined to `tf` by `Question_ID`). Only rows with `Trang_thai_kiem_tra === 'Hợp lệ'` are used.
- A paper is built in `start()`: each multiple-choice question gets a `displayOptions` array
  (the options in the order the student will see them). **Anything shown to the student —
  review, CSV — must use the position in `displayOptions`, not the original A/B/C/D key**,
  or the letters will not match what was on screen.
- All bank text goes through `esc()` before reaching `innerHTML`. Keep it that way.
- State is saved to `localStorage` on every answer through the `LS` helper, which swallows
  storage errors — never call `localStorage` directly, or the page breaks where storage is
  blocked (Safari on `file://`, blocked site data).
- Image paths inside `BANK` are relative (`images/...`), so the page and its `images/` folder
  must always move together.

## The question banks
- Each exam's source spreadsheet lives in its own folder, next to the page it feeds —
  `public/lop6/tinhoc/hk1/Ngan_hang_cau_hoi_Tin_hoc_6.xlsx`. The site reads only the `BANK`
  object embedded in that folder's `index.html`, so changing the spreadsheet alone changes
  nothing. It ships with the site, which is fine: the keys are in the page source anyway.
- That bank was converted from a Word document and still carries defects — see "Known gaps in
  the content" in `README.md` before trusting a question or an answer key. The owner has
  reviewed them and chosen to leave them as they are.
- The Lịch sử và Địa lí bank came from a **scan with handwritten answers**. That scan is
  **not in the repository**, and no đề cương ever is: a scan shows a pupil's handwriting and name,
  and the material itself may be someone else's copyright. `.gitignore` blocks all of `decuong/`.
  Keeping a source out of `public/` only stops GitHub Pages serving it — the repo itself is
  world-readable, so never commit one at all. Read them from the owner's local copy.
  Its Địa lí half had no answer key at all, so those answers were written from the curriculum,
  and five Lịch sử answers contradict the handwriting. All of this is listed under "Known gaps"
  in `README.md`; do not quietly change an answer without saying so there.
- The Giáo dục công dân bank came from a **5-page phone scan with no text layer**, read off the
  images. Its 12 hand-marked đúng/sai ý all agree with the passages, so nothing contradicts the
  scan — but the đề cương itself is defective: Câu 15, 23 and 35 each have more than one correct
  answer, Câu 25 defines *lẽ phải* while offering only *sự thật*, and Câu 39 only works because
  the teacher struck out its "không". The owner reviewed these and chose to keep the marked
  answers. Twenty of the 32 đúng/sai ý were written from the curriculum. All of it is under
  "Known gaps" in `README.md`.
- The Vật lí and Sinh học banks came from **scans marked with a green highlighter**: a highlighted
  letter is the key, and a highlight struck with a pen ✗ was cancelled in favour of another option.
  On the Sinh học scan the loose pen ✓ ticks float in the margin and do **not** line up with the
  option they mark — read the highlight, not the tick. Five marked answers contradict the
  curriculum (Vật lí Câu 5 and 9; Sinh học Câu 15, 16 and 18) and none of the five is struck out.
  **The owner ruled on all five on 26/12/2026: Sinh học Câu 15 follows the scan, the other four
  keep the curriculum answer.** So Sinh học Câu 15 is the one question whose key is the đề cương's
  error on purpose — its `Giai_thich` says so to the pupil. Every one of the five records what the
  scan marked in `Ghi_chu`, and `README.md` lists them all; do not "fix" Câu 15 back.
- The Hoá học bank came from a **5-page phone scan of a printed workbook** ("Khoa học tự nhiên 6",
  chủ đề *Chất và sự biến đổi của chất*, the end-of-term revision set, Câu 1–50). Its marking
  convention is a third one: **the chosen letter is circled in purple ink**, and a circle struck
  through with a diagonal line was abandoned (Câu 17 and Câu 18, where the pupil settled on the
  right answer in the end). Loose ✓ ticks in the margin are not the key. Unlike the other two
  KHTN banks **nothing here contradicts the curriculum** — all 50 marked answers check out — so
  there is no open question on this subject. Its Bài 1–7 are topic groups assigned when the bank
  was built, not SGK numbers, and they are *not* the same topics as Vật lí's Bài 1–7.
