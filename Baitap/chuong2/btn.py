"""
THU THAP DU LIEU REVIEW KHACH SAN / RESORT TREN AGODA

Muc tieu:
- Khu vuc: Da Nang (cu), Hue, Hoi An
- Doi tuong: Khach san / Resort

Du lieu can thu thap:

1. Theo co so:
   - Ten co so luu tru
   - So sao
   - Diem danh gia tong the

2. Theo khach hang:
   - Noi dung review
   - So diem tong the
   - Thoi diem review
   - Quoc tich
   - Loai phong da thue
   - Di theo: nhom, ca nhan, gia dinh, ...

Cong nghe:
- Selenium: mo Chrome va cho JavaScript cua Agoda chay
- BeautifulSoup: phan tich HTML sau khi JavaScript da render
- Selenium Manager: tu dong quan ly ChromeDriver
- Output: agoda_reviews.txt

Luu y:
- Agoda co the thay doi giao dien / selector.
- Neu Agoda thay doi HTML, can cap nhat cac SELECTOR o phan CONFIG.
- Chi su dung voi so luong nho, phuc vu hoc tap.
"""

import re
import sys
import time
import os

# Console Windows mac dinh dung code page cu (vd cp1258), khong in duoc
# tieng Viet co dau -> ep stdout/stderr sang UTF-8 de tranh crash khi print().
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except Exception:
        pass

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementClickInterceptedException,
    WebDriverException,
    StaleElementReferenceException,
)

from bs4 import BeautifulSoup


# ============================================================
# CONFIG
# ============================================================

REGIONS = {
    "Da Nang": "https://www.agoda.com/city/da-nang-vn.html",
    "Hue": "https://www.agoda.com/city/hue-vn.html",
    "Hoi An": "https://www.agoda.com/city/hoi-an-vn.html",
}

# So luong khach san / resort moi khu vuc
SO_KS_MOI_KHU_VUC = 5

# So review toi da moi khach san
SO_REVIEW_MOI_KS = 30

# True = Chrome chay ngam
# False = hien cua so Chrome de debug
HEADLESS = True

# Thoi gian nghi giua cac lan crawl
DELAY = 2

# Thoi gian cho trang tai
PAGE_TIMEOUT = 60

# File output
OUTPUT_FILE = "agoda_reviews.txt"

# User-Agent
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0 Safari/537.36"
)


# ============================================================
# SELECTOR - TRANG DANH SACH KHACH SAN
# ============================================================

# Da xac nhan thuc te tren trang city/search cua Agoda (05/09/2026):
# "[data-selenium='base-card']" la selector dung, cac cai sau la fallback.
SEL_HOTEL_CARD = [
    "[data-selenium='base-card']",
    "[data-selenium='hotel-item']",
    "[data-selenium='hotel-card']",
    "[data-element-name='hotel-card']",
]

SEL_HOTEL_CARD_LINK = "a[href]"

SEL_HOTEL_CARD_NAME = [
    "[data-selenium='hotel-card-property-name']",
    "[data-selenium='hotel-name']",
    "[data-element-name='hotel-name']",
    "h3",
    "h4",
]


# ============================================================
# SELECTOR - TRANG CHI TIET KHACH SAN
# ============================================================

# Da xac nhan thuc te tren trang chi tiet khach san cua Agoda (05/09/2026)
SEL_PROPERTY_NAME = [
    "[data-selenium='hotel-header-name']",
    "[data-selenium='hotel-name']",
    "h1",
]

SEL_PROPERTY_STAR = [
    "[data-selenium='mosaic-hotel-rating']",
    "[data-selenium='hotel-star-rating']",
    "[data-element-name='star-rating']",
]

SEL_PROPERTY_SCORE = [
    "[data-selenium='hotel-header-review-score']",
    "[data-selenium='review-score']",
    "[data-selenium='hotel-review-score']",
    "[data-element-name='review-score']",
]


# ============================================================
# SELECTOR - REVIEW
# ============================================================

# Da xac nhan thuc te (05/09/2026) cau truc that cua 1 review Agoda:
#
#   div.Review-comment
#     div.Review-comment-left
#       p                                                     -> diem (vd "10.0Exceptional")
#       div[data-info-type="reviewer-name"]  <strong>ten</strong><span>from</span><span>Quoc gia</span>
#       div[data-info-type="group-name"]     <span>Di theo</span>       (Solo traveler/Couple/...)
#       div[data-info-type="room-type"]      <span>Loai phong</span>
#       div[data-info-type="stay-detail"]    <span>So dem o</span>
#     div.Review-comment-right
#       p[data-selenium="comment"]           -> noi dung review
#       span "Reviewed <ngay>"                -> KHONG co selector on dinh, phai tim theo
#                                                 noi dung text (xem parse_review())

SEL_REVIEW_ITEM = [
    ".Review-comment",
    "[data-selenium='review-item']",
    "[data-element-name='review-item']",
]

SEL_REVIEW_TEXT = [
    "[data-selenium='comment']",
    ".Review-comment-bodyText",
    "[data-selenium='review-comment']",
    "[data-selenium='review-comment-text']",
    ".Review-comment-bubbleContainer",
    ".Review-comment-body",
]

# Diem so KHONG co selector rieng - nam trong <p> DAU TIEN cua .Review-comment-left
SEL_REVIEW_SCORE = [
    ".Review-comment-left p",
    "[data-selenium='review-score']",
    "[data-element-name='review-score']",
    ".Review-comment-leftScore",
]

SEL_REVIEW_DATE = [
    "time",
    "[data-selenium='review-date']",
    "[data-element-name='review-date']",
]

# Quoc tich = <span> CUOI CUNG trong khoi [data-info-type='reviewer-name']
# (khoi nay la: <i class="flag..."><strong>ten</strong><span>from</span><span>Quoc gia</span>)
SEL_REVIEW_NATIONALITY = [
    "[data-info-type='reviewer-name'] span:last-of-type",
    "[data-selenium='reviewer-country-name']",
    "[data-element-name='reviewer-country-name']",
    ".Review-comment-reviewerFrom",
]

SEL_REVIEW_ROOMTYPE = [
    "[data-info-type='room-type'] span",
    "[data-info-type='room-type']",
    "[data-selenium='review-room-type']",
    "[data-element-name='review-room-type']",
    ".Review-comment-roomType",
]

SEL_REVIEW_TRAVELTYPE = [
    "[data-info-type='group-name'] span",
    "[data-info-type='group-name']",
    "[data-selenium='review-traveler-type']",
    "[data-element-name='review-traveler-type']",
    ".Review-comment-travelerType",
]


# ============================================================
# NUT XEM THEM REVIEW
# ============================================================

XPATH_LOAD_MORE_REVIEWS = """
//button[
    contains(
        translate(
            normalize-space(.),
            'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
            'abcdefghijklmnopqrstuvwxyz'
        ),
        'more review'
    )
    or contains(
        translate(
            normalize-space(.),
            'ABCDEFGHIJKLMNOPQRSTUVWXYZ',
            'abcdefghijklmnopqrstuvwxyz'
        ),
        'show more'
    )
    or contains(., 'Xem thêm')
    or contains(., 'xem thêm')
]
"""


# ============================================================
# HAM HO TRO
# ============================================================

def lay_text(element):
    """
    Lay text va chuan hoa khoang trang.
    """
    if not element:
        return ""

    try:
        text = element.get_text(" ", strip=True)
        return re.sub(r"\s+", " ", text).strip()
    except Exception:
        return ""


def lay_text_selector(parent, selectors):
    """
    Thu nhieu selector cho den khi tim thay element.
    """
    if not parent:
        return ""

    if isinstance(selectors, str):
        selectors = [selectors]

    for selector in selectors:
        try:
            element = parent.select_one(selector)
            text = lay_text(element)

            if text:
                return text
        except Exception:
            pass

    return ""


def lay_element_selector(parent, selectors):
    """
    Tra ve element dau tien tim thay.
    """
    if not parent:
        return None

    if isinstance(selectors, str):
        selectors = [selectors]

    for selector in selectors:
        try:
            element = parent.select_one(selector)

            if element:
                return element
        except Exception:
            pass

    return None


def lay_attr_selector(parent, selectors, attr):
    """
    Lay attribute cua element theo nhieu selector.
    """
    element = lay_element_selector(parent, selectors)

    if not element:
        return ""

    value = element.get(attr)

    return value.strip() if value else ""


def lay_so_diem(text):
    """
    Lay so dau tien trong chuoi.

    Vi du:
    '8.9' -> '8.9'
    '8,9' -> '8.9'
    '5 star hotel' -> '5'
    """
    if not text:
        return ""

    match = re.search(r"(\d+(?:[.,]\d+)?)", text)

    if not match:
        return ""

    return match.group(1).replace(",", ".")


def chuan_hoa_url(url):
    """
    Chuyen URL tuong doi thanh URL tuyet doi.
    """
    if not url:
        return ""

    url = url.strip()

    if url.startswith("//"):
        return "https:" + url

    if url.startswith("/"):
        return "https://www.agoda.com" + url

    return url


# ============================================================
# KHOI DONG CHROME
# ============================================================

def open_driver():
    """
    Khoi dong Chrome thong qua Selenium Manager.

    Khong:
    - hard-code duong dan chromedriver
    - tu chon port
    - dung socket
    - can cai chromedriver thu cong

    Selenium se tu dong tim / quan ly ChromeDriver phu hop.
    """

    print()
    print("=" * 60)
    print("DANG KHOI DONG GOOGLE CHROME")
    print("=" * 60)

    options = Options()

    # --------------------------------------------------------
    # HEADLESS
    # --------------------------------------------------------

    if HEADLESS:
        options.add_argument("--headless=new")
    else:
        options.add_argument("--start-maximized")

    # --------------------------------------------------------
    # KICH THUOC MAN HINH
    # --------------------------------------------------------

    options.add_argument("--window-size=1366,900")

    # --------------------------------------------------------
    # NGON NGU
    # --------------------------------------------------------

    options.add_argument("--lang=vi-VN")

    # --------------------------------------------------------
    # USER AGENT
    # --------------------------------------------------------

    options.add_argument(f"--user-agent={USER_AGENT}")

    # --------------------------------------------------------
    # CAC OPTION CO BAN
    # --------------------------------------------------------

    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-dev-shm-usage")

    # --------------------------------------------------------
    # KHONG DUNG PROFILE CHROME HIEN TAI
    #
    # Selenium se tao profile tam rieng.
    # Dieu nay tranh xung dot voi Chrome dang mo tren may.
    # --------------------------------------------------------

    # Khong add --user-data-dir
    # De Chrome tu tao profile tam cho Selenium.

    # --------------------------------------------------------
    # AUTOMATION
    # --------------------------------------------------------

    options.add_argument(
        "--disable-blink-features=AutomationControlled"
    )

    options.add_experimental_option(
        "excludeSwitches",
        ["enable-automation"]
    )

    options.add_experimental_option(
        "useAutomationExtension",
        False
    )

    # --------------------------------------------------------
    # KHOI DONG
    # --------------------------------------------------------

    try:
        driver = webdriver.Chrome(options=options)

        driver.set_page_load_timeout(PAGE_TIMEOUT)

        print("Chrome da khoi dong thanh cong.")
        print("Selenium Manager da tu xu ly ChromeDriver.")

        return driver

    except WebDriverException as e:

        print()
        print("=" * 60)
        print("LOI: KHONG THE KHOI DONG CHROME")
        print("=" * 60)

        print(str(e))

        print()
        print("Hay kiem tra:")
        print("1. Google Chrome da duoc cai dat.")
        print("2. Selenium da duoc cai dat / cap nhat.")
        print("3. Chrome co the tu khoi dong binh thuong.")
        print("4. Antivirus / Firewall khong chan ChromeDriver.")
        print()

        print("Thu lenh:")
        print("pip install -U selenium beautifulsoup4")

        print("=" * 60)

        raise


# ============================================================
# CHO TRANG TAI
# ============================================================

def cho_trang_tai(driver, timeout=20):
    """
    Cho document load xong.
    """

    try:

        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

    except TimeoutException:
        pass

    # Cho JavaScript Agoda tiep tuc render
    time.sleep(2)


# ============================================================
# DONG POPUP
# ============================================================

def dong_popup_neu_co(driver):
    """
    Thu dong cookie / popup neu Agoda hien ra.
    Khong co thi bo qua.
    """

    xpaths = [

        "//button[contains(., 'Accept')]",

        "//button[contains(., 'accept')]",

        "//button[contains(., 'Đồng ý')]",

        "//button[contains(., 'OK')]",

        "//button[contains(., 'Got it')]",

        "//button[@aria-label='Close']",

        "//button[@aria-label='Đóng']",

    ]

    for xpath in xpaths:

        try:

            buttons = driver.find_elements(
                By.XPATH,
                xpath
            )

            for button in buttons:

                try:

                    if button.is_displayed():

                        driver.execute_script(
                            "arguments[0].click();",
                            button
                        )

                        time.sleep(0.5)

                        return

                except (
                    StaleElementReferenceException,
                    WebDriverException
                ):
                    pass

        except Exception:
            pass


# ============================================================
# CUON TRANG
# ============================================================

def cuon_trang(driver, so_lan=5, delay=1):
    """
    Cuon trang de kich hoat lazy loading.
    """

    for _ in range(so_lan):

        try:

            driver.execute_script(
                """
                window.scrollBy(
                    0,
                    Math.max(
                        window.innerHeight,
                        800
                    )
                );
                """
            )

            time.sleep(delay)

        except WebDriverException:
            break


# ============================================================
# TIM HOTEL CARD
# ============================================================

def tim_hotel_cards(soup):
    """
    Thu nhieu selector de tim danh sach hotel.
    """

    cards = []

    for selector in SEL_HOTEL_CARD:

        try:

            found = soup.select(selector)

            if found:
                cards = found
                break

        except Exception:
            pass

    return cards


# ============================================================
# TIM REVIEW ITEMS
# ============================================================

def tim_review_items(soup):
    """
    Thu nhieu selector de tim review.
    """

    reviews = []

    for selector in SEL_REVIEW_ITEM:

        try:

            found = soup.select(selector)

            if found:
                reviews = found
                break

        except Exception:
            pass

    return reviews


# ============================================================
# BUOC 1:
# LAY DANH SACH KHACH SAN
# ============================================================

def lay_danh_sach_khach_san(
    driver,
    region_url,
    so_luong
):

    print()
    print("-" * 60)
    print("DANG LAY DANH SACH KHACH SAN")
    print("-" * 60)

    print("URL:", region_url)

    try:

        driver.get(region_url)

    except Exception as e:

        print("Khong mo duoc trang:", e)
        return []

    cho_trang_tai(driver)

    dong_popup_neu_co(driver)

    # Lazy loading
    cuon_trang(
        driver,
        so_lan=5,
        delay=1
    )

    soup = BeautifulSoup(
        driver.page_source,
        "html.parser"
    )

    cards = tim_hotel_cards(soup)

    print("So hotel card tim thay:", len(cards))

    if not cards:

        print()
        print(
            "!! KHONG TIM THAY HOTEL CARD."
        )

        print(
            "Can kiem tra selector Agoda."
        )

        return []

    ket_qua = []
    url_da_co = set()

    for card in cards:

        # ----------------------------------------------------
        # URL
        # ----------------------------------------------------

        link_tag = card.select_one(
            SEL_HOTEL_CARD_LINK
        )

        if not link_tag:
            continue

        href = link_tag.get("href")

        href = chuan_hoa_url(href)

        if not href:
            continue

        # Loai bo mot so link khong phai hotel
        if "agoda.com" not in href.lower():
            continue

        # ----------------------------------------------------
        # TEN HOTEL
        # ----------------------------------------------------

        ten = lay_text_selector(
            card,
            SEL_HOTEL_CARD_NAME
        )

        if not ten:
            ten = lay_text(link_tag)

        # ----------------------------------------------------
        # CHONG TRUNG
        # ----------------------------------------------------

        url_key = href.split("?")[0].rstrip("/")

        if url_key in url_da_co:
            continue

        url_da_co.add(url_key)

        ket_qua.append(
            {
                "url": href,
                "ten_goi_y": ten
            }
        )

        print(
            f"  [{len(ket_qua)}] "
            f"{ten or '(khong co ten)'}"
        )

        if len(ket_qua) >= so_luong:
            break

    print()
    print(
        f"Da chon {len(ket_qua)} "
        f"khach san."
    )

    return ket_qua


# ============================================================
# LAY THONG TIN CO SO
# ============================================================

def lay_thong_tin_co_so(soup):

    # --------------------------------------------------------
    # TEN
    # --------------------------------------------------------

    ten = lay_text_selector(
        soup,
        SEL_PROPERTY_NAME
    )

    # --------------------------------------------------------
    # SO SAO
    # --------------------------------------------------------

    so_sao = ""

    star_element = lay_element_selector(
        soup,
        SEL_PROPERTY_STAR
    )

    if star_element:

        title = (
            star_element.get("title")
            or star_element.get("aria-label")
            or ""
        )

        text = (
            title
            + " "
            + lay_text(star_element)
        )

        so_sao = lay_so_diem(text)

    # --------------------------------------------------------
    # DIEM CO SO
    # --------------------------------------------------------

    diem_co_so = ""

    score_element = lay_element_selector(
        soup,
        SEL_PROPERTY_SCORE
    )

    if score_element:

        diem_co_so = lay_so_diem(
            lay_text(score_element)
        )

    return {
        "ten_co_so": ten,
        "so_sao": so_sao,
        "diem_co_so": diem_co_so,
    }


# ============================================================
# MO RONG REVIEW
# ============================================================

def mo_rong_danh_sach_review(
    driver,
    so_luong_can
):

    print(
        "  Dang tai them review..."
    )

    so_lan = 0
    so_review_cu = 0

    while so_lan < 15:

        soup = BeautifulSoup(
            driver.page_source,
            "html.parser"
        )

        review_items = tim_review_items(
            soup
        )

        so_review_hien_tai = len(
            review_items
        )

        print(
            f"    Review hien tai: "
            f"{so_review_hien_tai}"
        )

        if so_review_hien_tai >= so_luong_can:
            break

        # ----------------------------------------------------
        # TIM NUT LOAD MORE
        # ----------------------------------------------------

        try:

            buttons = driver.find_elements(
                By.XPATH,
                XPATH_LOAD_MORE_REVIEWS
            )

            button_clicked = False

            for button in buttons:

                try:

                    if not button.is_displayed():
                        continue

                    driver.execute_script(
                        """
                        arguments[0].scrollIntoView({
                            block: 'center'
                        });
                        """,
                        button
                    )

                    time.sleep(0.5)

                    driver.execute_script(
                        "arguments[0].click();",
                        button
                    )

                    button_clicked = True

                    time.sleep(2)

                    break

                except (
                    StaleElementReferenceException,
                    WebDriverException
                ):
                    continue

            if button_clicked:

                so_lan += 1
                continue

        except Exception:
            pass

        # ----------------------------------------------------
        # NEU KHONG CO BUTTON:
        # CUON TRANG
        # ----------------------------------------------------

        try:

            driver.execute_script(
                "window.scrollBy(0, 1200);"
            )

            time.sleep(2)

        except WebDriverException:
            break

        # ----------------------------------------------------
        # KIEM TRA CO REVIEW MOI HAY KHONG
        # ----------------------------------------------------

        soup_moi = BeautifulSoup(
            driver.page_source,
            "html.parser"
        )

        review_moi = len(
            tim_review_items(soup_moi)
        )

        if review_moi <= so_review_cu:

            # Cuon them mot lan nua
            try:

                driver.execute_script(
                    "window.scrollBy(0, 1500);"
                )

                time.sleep(2)

            except Exception:
                pass

            soup_moi = BeautifulSoup(
                driver.page_source,
                "html.parser"
            )

            review_moi_2 = len(
                tim_review_items(soup_moi)
            )

            if review_moi_2 <= so_review_cu:
                break

        so_review_cu = review_moi
        so_lan += 1


# ============================================================
# PARSE MOT REVIEW
# ============================================================

def parse_review(review_soup):

    # --------------------------------------------------------
    # NOI DUNG
    # --------------------------------------------------------

    noi_dung = lay_text_selector(
        review_soup,
        SEL_REVIEW_TEXT
    )

    # --------------------------------------------------------
    # DIEM
    # --------------------------------------------------------

    diem = lay_text_selector(
        review_soup,
        SEL_REVIEW_SCORE
    )

    diem = lay_so_diem(diem)

    # --------------------------------------------------------
    # THOI DIEM
    # --------------------------------------------------------

    date_element = lay_element_selector(
        review_soup,
        SEL_REVIEW_DATE
    )

    thoi_diem = ""

    if date_element:

        thoi_diem = (
            date_element.get("datetime")
            or date_element.get("data-date")
            or lay_text(date_element)
        )

    # Fallback: Agoda khong gan class/attribute on dinh cho ngay
    # review, chi co the tim doan text bat dau bang "Reviewed"
    # (hoac "Đã đánh giá" neu Agoda hien tieng Viet).
    if not thoi_diem:

        date_string = review_soup.find(
            string=re.compile(
                r"^\s*(Reviewed|Đã đánh giá|Đã nhận xét)",
                re.IGNORECASE
            )
        )

        if date_string:

            thoi_diem = re.sub(
                r"^\s*(Reviewed|Đã đánh giá|Đã nhận xét)\s*(vào\s*)?",
                "",
                str(date_string),
                flags=re.IGNORECASE,
            ).strip()

    # --------------------------------------------------------
    # QUOC TICH
    # --------------------------------------------------------

    quoc_tich = lay_text_selector(
        review_soup,
        SEL_REVIEW_NATIONALITY
    )

    # --------------------------------------------------------
    # LOAI PHONG
    # --------------------------------------------------------

    loai_phong = lay_text_selector(
        review_soup,
        SEL_REVIEW_ROOMTYPE
    )

    # --------------------------------------------------------
    # DI THEO
    # --------------------------------------------------------

    di_theo = lay_text_selector(
        review_soup,
        SEL_REVIEW_TRAVELTYPE
    )

    return {
        "noi_dung_review": noi_dung,
        "diem_review": diem,
        "thoi_diem_review": thoi_diem,
        "quoc_tich": quoc_tich,
        "loai_phong": loai_phong,
        "di_theo": di_theo,
    }


# ============================================================
# LAY REVIEW CUA MOT KHACH SAN
# ============================================================

def lay_reviews_cua_khach_san(
    driver,
    hotel_url,
    so_luong
):

    try:

        driver.get(hotel_url)

    except Exception as e:

        print(
            "    Khong mo duoc hotel:",
            e
        )

        return {}, []

    cho_trang_tai(
        driver,
        timeout=25
    )

    dong_popup_neu_co(driver)

    # --------------------------------------------------------
    # LAY THONG TIN CO SO
    # --------------------------------------------------------

    soup = BeautifulSoup(
        driver.page_source,
        "html.parser"
    )

    thong_tin_co_so = (
        lay_thong_tin_co_so(soup)
    )

    # --------------------------------------------------------
    # CUON DEN REVIEW
    # --------------------------------------------------------

    cuon_trang(
        driver,
        so_lan=4,
        delay=1
    )

    # --------------------------------------------------------
    # MO RONG REVIEW
    # --------------------------------------------------------

    mo_rong_danh_sach_review(
        driver,
        so_luong
    )

    # --------------------------------------------------------
    # PARSE REVIEW
    # --------------------------------------------------------

    soup = BeautifulSoup(
        driver.page_source,
        "html.parser"
    )

    review_items = tim_review_items(
        soup
    )

    review_items = review_items[
        :so_luong
    ]

    reviews = []

    for index, item in enumerate(
        review_items,
        start=1
    ):

        try:

            review = parse_review(item)

            # ------------------------------------------------
            # MOT REVIEW HOP LE
            #
            # Chi bo qua neu HOAN TOAN khong co noi dung
            # va khong co diem.
            #
            # Cac truong phu co the de trong.
            # ------------------------------------------------

            if (
                review["noi_dung_review"]
                or review["diem_review"]
            ):

                reviews.append(review)

                print(
                    f"      Review {index}: OK"
                )

            else:

                print(
                    f"      Review {index}: "
                    f"bo qua - khong co noi dung/diem"
                )

        except Exception as e:

            print(
                f"      Review {index}: "
                f"loi parse - {e}"
            )

    # --------------------------------------------------------
    # BAO CAO
    # --------------------------------------------------------

    print(
        f"    Lay duoc {len(reviews)} review."
    )

    return (
        thong_tin_co_so,
        reviews
    )


# ============================================================
# KIEM TRA CHAT LUONG REVIEW
# ============================================================

def thong_ke_review(reviews):

    if not reviews:
        return

    tong = len(reviews)

    co_noi_dung = sum(
        bool(x["noi_dung_review"])
        for x in reviews
    )

    co_diem = sum(
        bool(x["diem_review"])
        for x in reviews
    )

    co_ngay = sum(
        bool(x["thoi_diem_review"])
        for x in reviews
    )

    co_quoc_tich = sum(
        bool(x["quoc_tich"])
        for x in reviews
    )

    co_phong = sum(
        bool(x["loai_phong"])
        for x in reviews
    )

    co_di_theo = sum(
        bool(x["di_theo"])
        for x in reviews
    )

    print()
    print("    Thong ke review:")

    print(
        f"      Noi dung : "
        f"{co_noi_dung}/{tong}"
    )

    print(
        f"      Diem     : "
        f"{co_diem}/{tong}"
    )

    print(
        f"      Thoi diem: "
        f"{co_ngay}/{tong}"
    )

    print(
        f"      Quoc tich: "
        f"{co_quoc_tich}/{tong}"
    )

    print(
        f"      Loai phong: "
        f"{co_phong}/{tong}"
    )

    print(
        f"      Di theo  : "
        f"{co_di_theo}/{tong}"
    )


# ============================================================
# MAIN
# ============================================================

def main():

    # --------------------------------------------------------
    # TAO FILE TXT NGAY TU DAU (dang khoi van ban, de doc)
    # --------------------------------------------------------

    f = open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    )

    f.flush()

    print()
    print("=" * 70)
    print("AGODA REVIEW CRAWLER")
    print("=" * 70)

    print(
        f"Khu vuc       : {len(REGIONS)}"
    )

    print(
        f"Khach san/vung: {SO_KS_MOI_KHU_VUC}"
    )

    print(
        f"Review/KS     : {SO_REVIEW_MOI_KS}"
    )

    print(
        f"Chrome headless: {HEADLESS}"
    )

    print(
        f"Output        : {OUTPUT_FILE}"
    )

    print("=" * 70)

    # --------------------------------------------------------
    # KHOI DONG CHROME
    # --------------------------------------------------------

    driver = None

    tong_so_dong = 0
    tong_so_ks = 0

    try:

        driver = open_driver()

        # ====================================================
        # DUYET TUNG KHU VUC
        # ====================================================

        for ten_khu_vuc, region_url in REGIONS.items():

            print()
            print()
            print("=" * 70)
            print(
                f"KHU VUC: {ten_khu_vuc}"
            )
            print("=" * 70)

            # ------------------------------------------------
            # LAY DANH SACH HOTEL
            # ------------------------------------------------

            danh_sach_ks = (
                lay_danh_sach_khach_san(
                    driver,
                    region_url,
                    SO_KS_MOI_KHU_VUC
                )
            )

            print(
                f"Tim thay/chon: "
                f"{len(danh_sach_ks)} "
                f"khach san"
            )

            # ------------------------------------------------
            # DUYET HOTEL
            # ------------------------------------------------

            for hotel_index, ks in enumerate(
                danh_sach_ks,
                start=1
            ):

                print()
                print("-" * 70)

                print(
                    f"[{ten_khu_vuc}] "
                    f"KHACH SAN {hotel_index}/"
                    f"{len(danh_sach_ks)}"
                )

                print(
                    "Ten goi y:",
                    ks["ten_goi_y"]
                )

                print(
                    "URL:",
                    ks["url"]
                )

                print("-" * 70)

                # ------------------------------------------------
                # DELAY
                # ------------------------------------------------

                time.sleep(DELAY)

                # ------------------------------------------------
                # CRAWL HOTEL
                # ------------------------------------------------

                try:

                    (
                        thong_tin_co_so,
                        reviews
                    ) = lay_reviews_cua_khach_san(
                        driver,
                        ks["url"],
                        SO_REVIEW_MOI_KS
                    )

                except Exception as e:

                    print()
                    print(
                        "    !! LOI KHI CRAWL KHACH SAN"
                    )

                    print(
                        "    ",
                        e
                    )

                    continue

                tong_so_ks += 1

                # ------------------------------------------------
                # FALLBACK TEN
                # ------------------------------------------------

                ten_co_so = (
                    thong_tin_co_so.get(
                        "ten_co_so"
                    )
                    or ks["ten_goi_y"]
                )

                so_sao = (
                    thong_tin_co_so.get(
                        "so_sao",
                        ""
                    )
                )

                diem_co_so = (
                    thong_tin_co_so.get(
                        "diem_co_so",
                        ""
                    )
                )

                # ------------------------------------------------
                # THONG KE
                # ------------------------------------------------

                thong_ke_review(
                    reviews
                )

                # ------------------------------------------------
                # GHI FILE (dang khoi van ban)
                # ------------------------------------------------

                f.write("===================================\n")
                f.write(f"KHU VUC: {ten_khu_vuc}\n")
                f.write(f"KHACH SAN {tong_so_ks}: {ten_co_so}\n")
                f.write("===================================\n")
                f.write(f"So sao: {so_sao or 'khong xac dinh'}\n")
                f.write(f"Diem danh gia tong the: {diem_co_so or 'khong xac dinh'}\n\n")

                if not reviews:
                    f.write("(Khong tim thay review nao)\n\n")

                for r_idx, review in enumerate(reviews, start=1):

                    f.write(f"--- Review {r_idx} ---\n")
                    f.write(f"Noi dung: {review.get('noi_dung_review', '')}\n")
                    f.write(f"Diem tong the: {review.get('diem_review', '')}\n")
                    f.write(f"Thoi diem review: {review.get('thoi_diem_review', '')}\n")
                    f.write(f"Quoc tich: {review.get('quoc_tich', '')}\n")
                    f.write(f"Loai phong: {review.get('loai_phong', '')}\n")
                    f.write(f"Di theo: {review.get('di_theo', '')}\n\n")

                    tong_so_dong += 1

                # ------------------------------------------------
                # LUU NGAY XUONG DIA
                # ------------------------------------------------

                f.flush()

                print()
                print(
                    f"    Da ghi {len(reviews)} "
                    f"review vao {OUTPUT_FILE}"
                )

    except KeyboardInterrupt:

        print()
        print(
            "Nguoi dung da dung chuong trinh."
        )

    except Exception as e:

        print()
        print("=" * 70)
        print("CHUONG TRINH GAP LOI")
        print("=" * 70)

        print(str(e))

    finally:

        # --------------------------------------------------------
        # DONG CHROME
        # --------------------------------------------------------

        if driver:

            try:
                driver.quit()
            except Exception:
                pass

        # --------------------------------------------------------
        # DONG FILE
        # --------------------------------------------------------

        try:
            f.flush()
            f.close()
        except Exception:
            pass

    # ========================================================
    # KET QUA
    # ========================================================

    print()
    print()
    print("=" * 70)
    print("HOAN THANH")
    print("=" * 70)

    print(
        f"So co so da xu ly: {tong_so_ks}"
    )

    print(
        f"Tong so review  : {tong_so_dong}"
    )

    print(
        f"File ket qua     : {OUTPUT_FILE}"
    )

    if os.path.exists(OUTPUT_FILE):

        try:

            size = os.path.getsize(
                OUTPUT_FILE
            )

            print(
                f"Dung luong file  : "
                f"{size / 1024:.2f} KB"
            )

        except Exception:
            pass

    if tong_so_dong == 0:

        print()
        print(
            "CANH BAO:"
        )

        print(
            "File da duoc tao "
            "nhung chua co review."
        )

        print(
            "Neu Chrome chay binh thuong "
            "nhung khong co du lieu,"
        )

        print(
            "can kiem tra selector Agoda."
        )

    print("=" * 70)


# ============================================================
# CHAY CHUONG TRINH
# ============================================================

if __name__ == "__main__":
    main()