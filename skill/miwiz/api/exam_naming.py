"""Approved public titles (2026-12-12); exam codes remain internal identity."""
import re

SKILLS = {'nghe': ('nghe', '듣기'), 'doc': ('đọc', '읽기'), 'viet': ('viết', '쓰기')}


def parts(code):
    match = re.fullmatch(r'PBT-T([12])-(\d{4})', code)
    if not match:
        raise ValueError('Invalid exam code')
    return ('I' if match[1] == '1' else 'II'), int(match[2])


def lesson_title(code, pdf_title, kind=None):
    level, number = parts(code)
    if level == 'II' and kind not in ('nv', 'doc'):
        raise ValueError('TOPIK II lesson requires nv/doc')
    base = f'Đề luyện thi TOPIK {level} số {number} - {pdf_title.strip()}'
    return base + (' - Nghe + Viết' if kind == 'nv' else ' - Đọc' if kind == 'doc' else '')


# TẠM TẮT đặt giá (2026-12-15, người dùng yêu cầu): bài mới đăng ở mức miễn phí (0),
# kiểm bài không đối chiếu giá, các lệnh đổi giá không chạy. Bật lại: đặt True.
PRICING_ENABLED = False


def lesson_price(code):
    # Quy tắc giá khi bật: đề 1-20 miễn phí, từ 21 là 5 MiCoin mỗi bài.
    return 0 if parts(code)[1] <= 20 else 5


def effective_price(code):
    return lesson_price(code) if PRICING_ENABLED else 0


def deck_title(code, kind):
    level, number = parts(code)
    if kind not in SKILLS or (level == 'I' and kind == 'viet'):
        raise ValueError('Invalid deck skill')
    vi, ko = SKILLS[kind]
    return f'Luyện {vi} TOPIK {level} số {number} - TOPIK {level} {ko}'


def deck_identity(title):
    # Legacy names are read only for discovery/duplicate protection, never generated.
    old = re.match(r'^\[(PBT-T[12]-\d{4})\].*? - (Nghe|Đọc|Viết) - ', title)
    if old:
        return old[1], {'Nghe': 'nghe', 'Đọc': 'doc', 'Viết': 'viet'}[old[2]]
    new = re.fullmatch(r'Luyện (nghe|đọc|viết) TOPIK (I|II) số ([1-9]\d*) - TOPIK (I|II) (듣기|읽기|쓰기)', title)
    if not new or new[2] != new[4]:
        return None
    kind = next(k for k, pair in SKILLS.items() if pair[0] == new[1])
    code = f'PBT-T{1 if new[2] == "I" else 2}-{int(new[3]):04d}'
    if new[2] == 'I' and kind == 'viet':
        return None
    return (code, kind) if deck_title(code, kind) == title else None


def lesson_matches(title, code):
    level, number = parts(code)
    return title.startswith(f'[{code}] ') or title.startswith(f'Đề luyện thi TOPIK {level} số {number} - ')


def pdf_title_from_deck(data):
    if data.get('pdf_title'):
        return data['pdf_title'].strip()
    if re.match(r'^\[PBT-T[12]-\d{4}\] Đề tham khảo số ', data.get('deckName', '')):
        return data['deckName'].split(' - ', 2)[-1].strip()
    raise ValueError('Missing pdf_title; rebuild bo-the JSON from PDF')
