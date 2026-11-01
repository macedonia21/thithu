# Thi thử Tin học 6 (tinhoc6) — working notes

Static mock-exam site served from `public/`, deployed to GitHub Pages
(https://macedonia21.github.io/tinhoc6/) by `.github/workflows/pages.yml` on every push to `main`.
`npm start` serves it locally (also on the LAN); `npm test` runs `node --test`.

## Working with the owner
- Reply in **Vietnamese** when the owner writes Vietnamese.
- **Commit** finished work, but **ask before pushing** (pushing publishes the live site).
- Verify in the browser before reporting done: start a paper, answer it, submit, open
  **Xem chi tiết**; check light and dark theme and phone width (375px); nothing may overflow.

## How the app is put together
- Everything is in `public/index.html`: one `<style>`, the `BANK` object, then the logic.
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

## The question bank
- `Ngan_hang_cau_hoi_Tin_hoc_6.xlsx` is the source, but the site reads only the `BANK` object
  embedded in `public/index.html`. Changing the spreadsheet alone changes nothing.
- The bank was converted from a Word document and still carries defects — see "Known gaps in
  the content" in `README.md` before trusting a question or an answer key.
