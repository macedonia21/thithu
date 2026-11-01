# Thi thử Tin học 6

A mock-exam website for the Vietnamese Grade 6 Informatics curriculum. It builds a random paper
from a question bank, times it, marks it and shows a full answer review — all in one HTML file
that also works offline.

**Live site:** https://macedonia21.github.io/tinhoc6/

## What a student can do

| Step | What the page offers |
|---|---|
| Thiết lập | Pick lessons, difficulty levels (NB / TH / VD), paper type, number of questions, time limit and pass mark |
| Làm bài | Shuffled questions and options, question navigator, mark-for-review, progress bar, countdown with auto-submit |
| Nộp bài | Score out of 10, correct counts for each part, time taken |
| Xem chi tiết | Every question with all four options in full, the chosen answer in green or red and the correct answer in green |
| Sau đó | Retake the same paper, build a new one, print the result or export it to CSV |

Work in progress is saved to the browser, so closing the tab does not lose the paper —
**Tiếp tục bài đang làm** picks it up again.

## Question bank

| | Count |
|---|---|
| Trắc nghiệm (multiple choice) | 70 — Bài 1 (20), Bài 2 (28), Bài 3 (22) |
| Đúng/Sai (true/false) | 30 — 5 per lesson, Bài 1–6 |
| Ý đúng/sai (sub-statements) | 120 — 4 per true/false question |
| Câu có hình (with a figure) | 10, using 9 images |

The bank lives in `Ngan_hang_cau_hoi_Tin_hoc_6.xlsx` and is embedded in the page as a `BANK`
object, so the site needs no server or network. **Editing the spreadsheet does not change the
site** — the `BANK` object in `public/index.html` has to be regenerated from it.

### Scoring

Every item is worth the same: `score = correct items / total items × 10`, where one
Đúng/Sai sub-statement counts as one item, the same as a whole multiple-choice question.
A paper of 20 trắc nghiệm + 5 đúng/sai is therefore 40 items, half of them from the
đúng/sai part.

### Known gaps in the content

- Bài 4, 5 and 6 have **no multiple-choice questions** — only đúng/sai. Choosing just those
  lessons with the default settings fails with "Không đủ câu".
- `MC_Bai01_VD_005` and `MC_Bai01_VD_006` refer to a "bảng chỉ dẫn" figure that was never
  extracted from the source document, so they cannot be answered as they stand.
- `MC_Bai02_VD_007` has two identical options (B and C).
- `MC_Bai03_VD_008` states 5 GB per hour of film, which gives 273 films on a 2 TB disk;
  the key says 341, which only works at 4 GB per hour.
- No question has an explanation (`Giai_thich` is empty everywhere), so the review shows
  right and wrong but never why.

## Running it locally

```
npm start
```

Serves `public/` on http://localhost:3000, and prints a LAN address so a phone or tablet on the
same Wi-Fi can open it too. No dependencies to install.

You can also just open `public/index.html` in a browser — everything works offline from the file.

## Project structure

```
public/index.html        the whole app: layout, styles, question bank and logic
public/images/           9 figures referenced by questions
server.js                static file server for npm start
Ngan_hang_cau_hoi_Tin_hoc_6.xlsx   source question bank (not published)
.github/workflows/pages.yml        deploys public/ to GitHub Pages on every push to main
```
