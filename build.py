# 머리말·꼬리말을 각 페이지에 넣어 html을 만듭니다.  python3 build.py
FORM_EXP = "https://docs.google.com/forms/d/e/1FAIpQLScEUV7PgqfAqNGMxMbVFtqEJDz9z2XmMI4rwjwBFpkCWktYZA/viewform"
FORM_BUY = "https://docs.google.com/forms/d/e/1FAIpQLScpg9Q_mOhmJunLo6QLfyz0WSfNGh3GLwMVwG9OVW15jUWq3g/viewform"
FORM_AS  = "https://docs.google.com/forms/d/e/1FAIpQLSeM28R0FSPWgSs4hOVzs38v_CbsgSQOBelEFMiYg9fz6sAhbQ/viewform"
VER = "20261217m"
MENU = [("about","회사소개"),("product","제품소개"),("technology","핵심기술"),("experience","체험안내"),("partnership","사업제휴"),("media","미디어"),("support","고객지원")]

def head(title, desc, on_about):
    nav = "".join(f'<a href="{"" if on_about else "about.html"}#{k}" data-sec="{k}">{v}</a>' for k,v in MENU)
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="naver-site-verification" content="cd23968c2166a4ed65205a2f71c1a755c491abff">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://isurf.kr/">
<meta property="og:image" content="https://isurf.kr/img/og-image.jpg">
<link rel="icon" href="img/favicon.png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="css/style.css?v={VER}">
</head>
<body>
<header class="hd">
  <div class="wrap">
    <a class="logo" href="index.html"><picture><source media="(max-width:767px)" srcset="img/logo-mobile.png"><img src="img/logo-header.png" alt="iSurf-Air 아이서프에어"></picture></a>
    <nav>{nav}</nav>
    <a class="btn-cta" href="{FORM_EXP}" target="_blank" rel="noopener">체험 예약</a>
    <button class="menu-btn" aria-label="메뉴"><span></span><span></span><span></span></button>
  </div>
</header>
'''

FOOT = '''<footer class="ft">
  <div class="wrap">
    <div class="top">
      <div class="left">
        <div class="co">
          <b>주식회사 펑 PUNG Co., Ltd.</b>
          <p>M. <a href="tel:010-3956-2370">010-3956-2370</a> | <a href="tel:010-8797-5250">010-8797-5250</a></p>
        </div>
        <div class="slogan en">Ride the Wave,<br>Live the Moment.</div>
      </div>
      <div class="right">
        <div class="meta">대표 : 전승택, 김상연<br>사업자등록번호 : 354-86-03757<br><span style="white-space:nowrap">통신판매업 : 2024-강원양양-0027호</span><br>주소 : (25003) 강원특별자치도 양양군<br>강현면 동해대로 3337-1, 1층<br>F. 0508-943-0099<br>E. <a href="mailto:11kingdom@naver.com">11kingdom@naver.com</a></div>
        <div class="links"><a href="privacy.html">개인정보처리방침</a><br><a href="https://blog.naver.com/11kingdom" target="_blank" rel="noopener">블로그</a> | <a href="https://www.instagram.com/isurfair" target="_blank" rel="noopener">인스타그램</a></div>
      </div>
    </div>
    <div class="copy">© PUNG Co., Ltd. All rights reserved.</div>
  </div>
</footer>
<button class="totop" aria-label="맨 위로">↑</button>
<script src="js/main.js?v=''' + VER + '''"></script>
</body>
</html>
'''

def page(src, out, title, desc, on_about):
    body = open(src, encoding="utf-8").read()
    body = body.replace("{FORM_EXP}", FORM_EXP).replace("{FORM_BUY}", FORM_BUY).replace("{FORM_AS}", FORM_AS)
    open(out, "w", encoding="utf-8").write(head(title, desc, on_about) + body + FOOT)

D = "파도 없이, 면허 없이. 누구나 물 위로 — 1인용 전동 워터보드 iSurf-Air(아이서프에어), 주식회사 펑"
page("src/index.body.html", "index.html", "iSurf-Air 아이서프에어", D, False)
page("src/about.body.html", "about.html", "iSurf-Air 아이서프에어 | 회사·제품 소개", D, True)
page("src/privacy.body.html", "privacy.html", "개인정보처리방침 | iSurf-Air 아이서프에어", D, False)
print("ok")
