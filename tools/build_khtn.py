# -*- coding: utf-8 -*-
"""Gộp ba ngân hàng Vật lí / Sinh học / Hoá học thành môn Khoa học tự nhiên.

   Chạy ở thư mục gốc repo:
       python -I -X utf8 tools/build_khtn.py

   Cần: pip install openpyxl

   Sinh ra:
       public/lop6/khoahoctunhien/hk1/Ngan_hang_cau_hoi_KHTN_6.xlsx
       public/lop6/khoahoctunhien/hk1/index.html      (chép từ trang Hoá học)

   Nguồn là ba file .xlsx của ba môn; script đối chiếu lại với BANK đang nhúng
   trong index.html của từng môn để chắc chắn hai bên không lệch nhau.
"""
import io, json, os, re, shutil, sys
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = os.getcwd()
MONS = [('VL', 'Vật lí', 'vatly', 'Ngan_hang_cau_hoi_Vat_li_6.xlsx'),
        ('SH', 'Sinh học', 'sinhhoc', 'Ngan_hang_cau_hoi_Sinh_hoc_6.xlsx'),
        ('HH', 'Hoá học', 'hoahoc', 'Ngan_hang_cau_hoi_Hoa_hoc_6.xlsx')]
DIR = os.path.join('public', 'lop6', 'khoahoctunhien', 'hk1')
SRC = os.path.join('public', 'lop6', 'hoahoc', 'hk1', 'index.html')
OUT_XLSX = os.path.join(DIR, 'Ngan_hang_cau_hoi_KHTN_6.xlsx')
OUT_HTML = os.path.join(DIR, 'index.html')
KEY = 'thithu_lop6_khoahoctunhien_hk1_v1'
TITLE = 'Thi thử Khoa học tự nhiên 6 — Học kỳ I'
H1 = 'KHOA HỌC TỰ NHIÊN 6 · HỌC KỲ I'
CSV = 'Ket_qua_KHTN_6.csv'

HDR = ['ID', 'Bai', 'Ten_bai', 'Muc_do', 'So_thu_tu_goc', 'Noi_dung_cau_hoi',
       'Phuong_an_A', 'Phuong_an_B', 'Phuong_an_C', 'Phuong_an_D', 'Dap_an_dung',
       'Noi_dung_dap_an', 'Giai_thich', 'Co_hinh_anh', 'Image', 'Image_Alt',
       'Image_Position', 'Trang_thai_lien_ket_anh', 'Trang_thai_kiem_tra',
       'Ghi_chu', 'Nguon']


def rows(ws):
    hdr = [c.value for c in ws[1]]
    return [dict(zip(hdr, r)) for r in ws.iter_rows(min_row=2, values_only=True)
            if any(v is not None for v in r)]


def live_bank(folder):
    """BANK đang nhúng trong index.html của một môn."""
    t = io.open(os.path.join('public', 'lop6', folder, 'hk1', 'index.html'),
                encoding='utf-8').read()
    return json.loads(re.search(r'const BANK=(\{.*?\});', t, re.S).group(1))


# ---------- 1. Gộp ----------
merged = []
per_mon = {}
for ma, ten, folder, fn in MONS:
    wb = openpyxl.load_workbook(os.path.join('public', 'lop6', folder, 'hk1', fn))
    assert [c.value for c in wb['Cau_hoi_trac_nghiem'][1]] == HDR, 'đầu cột lạ: ' + folder
    assert not rows(wb['Cau_hoi_dung_sai']), folder + ' có câu đúng/sai'
    src = rows(wb['Cau_hoi_trac_nghiem'])

    live = live_bank(folder)
    assert not live['tf'] and not live['details'], folder
    assert len(live['mc']) == len(src), '%s: xlsx %d câu, trang %d câu' % (
        folder, len(src), len(live['mc']))
    for a, b in zip(src, live['mc']):
        for k in HDR:
            x = '' if a[k] is None else str(a[k])
            y = '' if b.get(k) is None else str(b.get(k))
            assert x == y, '%s %s/%s: xlsx %r ≠ trang %r' % (folder, a['ID'], k, x, y)

    for r in src:
        assert r['ID'].startswith('MC_'), r['ID']
        assert r['Dap_an_dung'] in 'ABCD', r['ID']
        assert r['Noi_dung_dap_an'] == r['Phuong_an_' + r['Dap_an_dung']], r['ID']
        assert str(r['Trang_thai_kiem_tra']) == 'Hợp lệ', r['ID']
        assert r['Giai_thich'], r['ID']
        q = dict(r)
        q['ID'] = 'MC_%s_%s' % (ma, r['ID'][3:])
        q['Mon'], q['Ma_mon'] = ten, ma
        merged.append(q)
    per_mon[ma] = len(src)

ids = [q['ID'] for q in merged]
assert len(set(ids)) == len(ids), 'ID trùng sau khi gộp'
pairs = [(q['Ma_mon'], q['So_thu_tu_goc']) for q in merged]
assert len(set(pairs)) == len(pairs), 'trùng (môn, số thứ tự gốc)'

# ---------- 1b. Ảnh: chép sang thư mục mới, đổi tên theo ID mới ----------
os.makedirs(DIR, exist_ok=True)
imgdir = os.path.join(DIR, 'images')
pics = []
for q in merged:
    if q['Co_hinh_anh'] != 'Có':
        assert not q['Image'], q['ID']
        continue
    folder = {ma: f for ma, _, f, _ in MONS}[q['Ma_mon']]
    old_rel = q['Image']
    assert old_rel.startswith('images/'), old_rel
    ext = os.path.splitext(old_rel)[1]
    src_img = os.path.join('public', 'lop6', folder, 'hk1', *old_rel.split('/'))
    assert os.path.isfile(src_img), src_img
    new_name = q['ID'] + ext
    os.makedirs(imgdir, exist_ok=True)
    shutil.copyfile(src_img, os.path.join(imgdir, new_name))
    q['Image'] = 'images/' + new_name
    pics.append((q, new_name, src_img))

# ---------- 2. File .xlsx gộp ----------
HF, HFill = Font(bold=True, color='FFFFFF'), PatternFill('solid', fgColor='1F4E78')
HA = Alignment(wrap_text=True, vertical='center')
BA = Alignment(wrap_text=True, vertical='top')
XHDR = HDR[:1] + ['Mon', 'Ma_mon'] + HDR[1:]
WIDTHS = {'ID': 24, 'Mon': 11, 'Ma_mon': 9, 'Ten_bai': 26, 'Noi_dung_cau_hoi': 52,
          'Phuong_an_A': 26, 'Phuong_an_B': 26, 'Phuong_an_C': 26, 'Phuong_an_D': 26,
          'Noi_dung_dap_an': 26, 'Giai_thich': 56, 'Ghi_chu': 40, 'Nguon': 34}


def sheet(wb, title, headers, body):
    ws = wb.create_sheet(title)
    ws.append(headers)
    for c in ws[1]:
        c.font, c.fill, c.alignment = HF, HFill, HA
    for r in body:
        ws.append(list(r))
    for i, h in enumerate(headers, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = WIDTHS.get(h, 14)
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = BA
    ws.freeze_panes = 'A2'
    return ws


wb = Workbook()
wb.remove(wb.active)
sheet(wb, 'Cau_hoi_trac_nghiem', XHDR, [[q[h] for h in XHDR] for q in merged])
sheet(wb, 'Cau_hoi_dung_sai',
      ['ID', 'Mon', 'Ma_mon', 'Bai', 'Ten_bai', 'So_thu_tu_goc', 'Noi_dung_tinh_huong',
       'Giai_thich', 'Co_hinh_anh', 'Image', 'Image_Alt', 'Image_Position',
       'Trang_thai_lien_ket_anh', 'Trang_thai_kiem_tra', 'Ghi_chu', 'Nguon'], [])
sheet(wb, 'Chi_tiet_dung_sai',
      ['Detail_ID', 'Question_ID', 'Ky_hieu_y', 'Noi_dung_nhan_dinh', 'Dap_an_dung',
       'Giai_thich', 'Trang_thai_kiem_tra', 'Ghi_chu'], [])
sheet(wb, 'Danh_muc_anh',
      ['Image_ID', 'Ten_file_anh', 'Duong_dan_tuong_doi', 'Dinh_dang', 'Question_ID',
       'Detail_ID', 'Anh_dung_chung', 'Danh_sach_ID_su_dung',
       'Thu_tu_xuat_hien_trong_Word', 'Vi_tri_trong_cau_hoi', 'Mo_ta_anh',
       'Trang_thai_file', 'Trang_thai_lien_ket', 'Ghi_chu'],
      [['IMG_%03d' % (i + 1), fn, q['Image'], os.path.splitext(fn)[1][1:].upper(),
        q['ID'], None, 'Không', q['ID'], i + 1, q['Image_Position'], q['Image_Alt'],
        'Đã trích xuất', 'Đã liên kết', 'Chép từ %s' % src.replace(os.sep, '/')]
       for i, (q, fn, src) in enumerate(pics)])

report = [['Hạng mục', 'Giá trị']]
report.append(['Nguồn', 'Gộp từ ba ngân hàng Vật lí 6, Sinh học 6 và Hoá học 6, '
                        'học kỳ I — không có câu nào được viết thêm.'])
report.append(['Tổng số câu trắc nghiệm', len(merged)])
for ma, ten, _, _ in MONS:
    report.append(['Số câu — ' + ten, per_mon[ma]])
for lv, name in (('NB', 'Nhận biết'), ('TH', 'Thông hiểu'), ('VD', 'Vận dụng')):
    report.append(['Mức độ ' + name, sum(1 for q in merged if q['Muc_do'] == lv)])
for k in 'ABCD':
    report.append(['Đáp án ' + k, sum(1 for q in merged if q['Dap_an_dung'] == k)])
report.append(['Số câu đúng/sai', 0])
report.append(['Số câu có hình', len(pics)])
report.append(['Lưu ý', 'ID được thêm mã môn (MC_VL_…, MC_SH_…, MC_HH_…) vì Vật lí và '
                        'Hoá học cùng đánh số Bài 1–7 cho hai nhóm chủ đề khác nhau. '
                        'So_thu_tu_goc là số câu trong đề cương của chính môn đó.'])
report.append(['Cách dựng lại', 'tools/build_khtn.py — đọc lại ba file .xlsx, '
                                'sửa một môn thì chạy lại script để trang KHTN khớp theo.'])
sheet(wb, 'Bao_cao_kiem_tra', report[0], report[1:])
os.makedirs(DIR, exist_ok=True)
wb.save(OUT_XLSX)

# ---------- 3. Trang thi ----------
s = io.open(SRC, encoding='utf-8').read()


def sub(old, new, n=1):
    global s
    assert s.count(old) == n, 'tìm thấy %d lần (cần %d): %.80s' % (s.count(old), n, old)
    s = s.replace(old, new)


# 3a. CSS cho nhóm bài theo môn
sub('.checks label{font-weight:500;border:1px solid var(--line);padding:8px 11px;'
    'border-radius:9px;margin:0}',
    '.checks label{font-weight:500;border:1px solid var(--line);padding:8px 11px;'
    'border-radius:9px;margin:0}'
    '.mongroup{margin-bottom:12px}.mongroup .checks+.checks{margin-top:8px}'
    '.checks label.monhead{font-weight:700;background:#e8f2fc}'
    '.dark .checks label.monhead{background:#20344d}')

# 3b. Bốn chỗ riêng của môn + danh sách môn
sub('<title>Thi thử Hoá học 6 — Học kỳ I</title>', '<title>%s</title>' % TITLE)
sub('<h1>HOÁ HỌC 6 · HỌC KỲ I</h1>', '<h1>%s</h1>' % H1)
sub("KEY='thithu_lop6_hoahoc_hk1_v1';let state={};",
    "KEY='%s';const MONS=[{ma:'VL',ten:'Vật lí'},{ma:'SH',ten:'Sinh học'},"
    "{ma:'HH',ten:'Hoá học'}],MI=Object.fromEntries(MONS.map((m,i)=>[m.ma,i]));"
    "let state={};" % KEY)
sub("a.download='Ket_qua_Hoa_hoc_6.csv'", "a.download='%s'" % CSV)

# 3c. Trang thiết lập: ô chọn bài gộp thành ba nhóm, mỗi nhóm bật/tắt được cả môn
sub("let lessons=[...new Map([...mc,...tf].map(x=>[String(x.Bai),x.Ten_bai])).entries()]"
    ".sort((a,b)=>+a[0]-+b[0]);$('#lessonChecks').innerHTML=lessons.map(([n,t])=>"
    "`<label><input type=\"checkbox\" name=\"lesson\" value=\"${esc(n)}\" checked> "
    "Bài ${esc(n)}: ${esc(t).replace(/\\s*\\(\\d+ câu\\)$/,'')}</label>`).join('');",
    "$('#lessonChecks').innerHTML=MONS.map(m=>{let qs=[...mc,...tf].filter(x=>x.Ma_mon===m.ma);"
    "if(!qs.length)return'';let lessons=[...new Map(qs.map(x=>[String(x.Bai),x.Ten_bai]))"
    ".entries()].sort((a,b)=>+a[0]-+b[0]);return`<div class=\"mongroup\"><div class=\"checks\">"
    "<label class=\"monhead\"><input type=\"checkbox\" class=\"monToggle\" "
    "data-mon=\"${esc(m.ma)}\" checked> ${esc(m.ten)} <span class=\"small\">"
    "(${lessons.length} bài · ${qs.length} câu)</span></label></div><div class=\"checks\">"
    "${lessons.map(([n,t])=>`<label><input type=\"checkbox\" name=\"lesson\" "
    "value=\"${esc(m.ma)}:${esc(n)}\" checked> Bài ${esc(n)}: "
    "${esc(t).replace(/\\s*\\(\\d+ câu\\)$/,'')}</label>`).join('')}</div></div>`}).join('');"
    "$$('.monToggle').forEach(b=>b.onchange=()=>$$('input[name=lesson]').forEach(x=>"
    "{if(x.value.startsWith(b.dataset.mon+':'))x.checked=b.checked}));")

# 3d. Bốc câu theo tỷ lệ số câu sẵn có của từng môn, không trộn thì xếp theo môn → bài
sub("function start(){let lessons=chosen('lesson'),levels=chosen('level'),"
    "nm=+$('#mcCount').value;if(!lessons.length)return msg('Hãy chọn ít nhất một bài.');"
    "let pm=mc.filter(x=>lessons.includes(String(x.Bai))&&levels.includes(x.Muc_do));"
    "if(nm>pm.length)return msg(`Không đủ câu. Tối đa: ${pm.length} trắc nghiệm.`);"
    "if(nm<1)return msg('Số câu phải lớn hơn 0.');let qs=shuffle(pm).slice(0,nm);"
    "if($('#shuffleQ').checked)qs=shuffle(qs);",
    "function pickByMon(pool,n){let gs=MONS.map(m=>shuffle(pool.filter(x=>x.Ma_mon===m.ma)))"
    ".filter(a=>a.length);if(gs.length<2)return shuffle(pool).slice(0,n);"
    "let take=gs.map(a=>{let e=n*a.length/pool.length;"
    "return{a,k:Math.min(Math.floor(e),a.length),r:e%1}}),"
    "left=n-take.reduce((s,t)=>s+t.k,0);[...take].sort((x,y)=>y.r-x.r).forEach(t=>"
    "{if(left>0&&t.k<t.a.length){t.k++;left--}});while(left>0)"
    "{let t=take.find(t=>t.k<t.a.length);if(!t)break;t.k++;left--}"
    "return take.flatMap(t=>t.a.slice(0,t.k))}\n"
    "function start(){let lessons=chosen('lesson'),levels=chosen('level'),"
    "nm=+$('#mcCount').value;if(!lessons.length)return msg('Hãy chọn ít nhất một bài.');"
    "let pm=mc.filter(x=>lessons.includes(x.Ma_mon+':'+x.Bai)&&levels.includes(x.Muc_do));"
    "if(nm>pm.length)return msg(`Không đủ câu. Tối đa: ${pm.length} trắc nghiệm.`);"
    "if(nm<1)return msg('Số câu phải lớn hơn 0.');let qs=pickByMon(pm,nm);"
    "if($('#shuffleQ').checked)qs=shuffle(qs);else qs.sort((a,b)=>MI[a.Ma_mon]-MI[b.Ma_mon]"
    "||a.Bai-b.Bai||a.So_thu_tu_goc-b.So_thu_tu_goc);")

# 3e. Tên môn trên đầu mỗi câu
sub("· ${q.type==='mc'?'Trắc nghiệm':'Đúng/Sai'} · Bài ${esc(q.Bai)}",
    "· ${esc(q.Mon)} · Bài ${esc(q.Bai)}")

# 3f. Bảng kết quả: thêm một ô điểm cho mỗi môn có trong đề
sub("<div class=stat><b>${dur} phút</b>Thời gian</div>${auto?",
    "<div class=stat><b>${dur} phút</b>Thời gian</div>"
    "${MONS.map(m=>{let qs=state.questions.filter(q=>q.Ma_mon===m.ma);return qs.length?"
    "`<div class=stat><b>${qs.filter(q=>state.answers[q.ID]===q.Dap_an_dung).length}"
    "/${qs.length}</b>${esc(m.ten)}</div>`:''}).join('')}${auto?")

# 3g. Xem lại: lọc thêm theo môn, và ghi tên môn trên mỗi câu
sub("<option value=\"image\">Có hình</option></select>",
    "<option value=\"image\">Có hình</option>"
    "${MONS.map(m=>`<option value=\"mon:${esc(m.ma)}\">Chỉ ${esc(m.ten)}</option>`)"
    ".join('')}</select>")
sub("f==='image'&&!q.images.length)return;",
    "f==='image'&&!q.images.length||f.startsWith('mon:')&&q.Ma_mon!==f.slice(4))return;")
sub("<h3>Câu ${i+1} · ${ok?'Đúng':'Sai/Chưa đủ'}</h3>",
    "<h3>Câu ${i+1} · ${esc(q.Mon)} · ${ok?'Đúng':'Sai/Chưa đủ'}</h3>")

# 3h. CSV: thêm cột Môn
sub("[['STT','ID','Loại','Bài','Mức độ','Đáp án người dùng','Đáp án đúng','Kết quả']]",
    "[['STT','ID','Môn','Loại','Bài','Mức độ','Đáp án người dùng','Đáp án đúng','Kết quả']]")
sub("lines.push([i+1,q.ID,'Trắc nghiệm',q.Bai,q.Muc_do,",
    "lines.push([i+1,q.ID,q.Mon,'Trắc nghiệm',q.Bai,q.Muc_do,")
sub("lines.push([i+1,d.Detail_ID,'Đúng/Sai',q.Bai,'',",
    "lines.push([i+1,d.Detail_ID,q.Mon,'Đúng/Sai',q.Bai,'',")

# ---------- 4. Nhúng BANK ----------
bank = {'mc': [{h: (q[h] if h in q else None)
                for h in HDR[:1] + ['Mon', 'Ma_mon'] + HDR[1:]} for q in merged],
        'tf': [], 'details': []}
payload = json.dumps(bank, ensure_ascii=False, separators=(',', ':'))
lines = s.split('\n')
assert lines[10].startswith('<script>const BANK={'), 'BANK không nằm ở dòng 11'
lines[10] = '<script>const BANK=' + payload + ';'
s = '\n'.join(lines)

for dead in ('thithu_lop6_hoahoc', 'Hoá học 6 — Học kỳ I', 'HOÁ HỌC 6 ·', 'Ket_qua_Hoa_hoc_6',
             "lessons.includes(String(x.Bai))"):
    assert dead not in s, 'vẫn còn: ' + dead

io.open(OUT_HTML, 'w', encoding='utf-8', newline='').write(s)
print('Đã ghi %s' % OUT_XLSX)
print('Đã ghi %s — %d câu (%s), BANK %d KB, %d dòng'
      % (OUT_HTML, len(merged),
         ' + '.join('%s %d' % (ten, per_mon[ma]) for ma, ten, _, _ in MONS),
         len(payload) // 1024, len(lines)))
