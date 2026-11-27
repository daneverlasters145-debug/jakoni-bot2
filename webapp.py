import hashlib
import hmac
import json
import os
import re
import time
import secrets
import random
import asyncio
import aiohttp

from pathlib import Path
from urllib.parse import parse_qsl, quote
from decimal import Decimal

import aiosqlite
from fastapi import FastAPI, Header, HTTPException, Depends
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel


BOT_TOKEN = os.getenv('BOT_TOKEN', '').strip()
DB_PATH = os.getenv('DB_PATH', 'jakoni.sqlite3')
BOT_USERNAME = os.getenv(
    'BOT_USERNAME',
    'jakonigifts_bot'
).strip().lstrip('@')

BASE_DIR = Path(__file__).parent
WEB_DIR = BASE_DIR / 'webapp'

app = FastAPI(title='JAKONI Mini App')

WEB_DIR.mkdir(parents=True, exist_ok=True)

app.mount(
    '/static',
    StaticFiles(directory=WEB_DIR),
    name='static'
)


# =========================================================
# КЕЙСЫ
# =========================================================

CASES = [
    {
        'id': 'starter',
        'name': 'ПЕРВЫЙ ДРОП',
        'emoji': '🟣',
        'price': 3000,
        'lo': 100,
        'hi': 5000,
        'color': '#8065ff',
        'items': [
            ('Glock-18 | Candy Apple', 'Pistol', 100, 350),
            ('MP9 | Sand Dashed', 'SMG', 110, 400),
            ('P250 | Cassette', 'Pistol', 120, 500),
            ('Nova | Caged Steel', 'Shotgun', 140, 550),
            ('UMP-45 | Exposure', 'SMG', 160, 650),
            ('USP-S | Ticket to Hell', 'Pistol', 180, 800),
            ('M4A1-S | Night Terror', 'Rifle', 220, 1100),
            ('AK-47 | Slate', 'Rifle', 300, 1800),
            ('AWP | Atheris', 'Sniper', 450, 3000),
            ('AK-47 | Redline', 'Rifle', 700, 5000)
        ]
    },
    {
        'id': 'bronze',
        'name': 'БРОНЗОВЫЙ РЕЙД',
        'emoji': '🥉',
        'price': 6700,
        'lo': 700,
        'hi': 12000,
        'color': '#b9784b',
        'items': [
            ('MAC-10 | Disco Tech', 'SMG', 700, 1800),
            ('Five-SeveN | Fairy Tale', 'Pistol', 800, 2200),
            ('M4A4 | Tooth Fairy', 'Rifle', 900, 2600),
            ('AK-47 | Ice Coaled', 'Rifle', 1000, 3200),
            ('AWP | Chromatic Aberration', 'Sniper', 1200, 4000),
            ('USP-S | Printstream', 'Pistol', 1500, 5200),
            ('Desert Eagle | Printstream', 'Pistol', 1800, 6500),
            ('AK-47 | Nightwish', 'Rifle', 2200, 8000),
            ('M4A1-S | Printstream', 'Rifle', 3500, 10000),
            ('AWP | Asiimov', 'Sniper', 5000, 12000)
        ]
    },
    {
        'id': 'silver',
        'name': 'СЕРЕБРЯНЫЙ АРСЕНАЛ',
        'emoji': '🥈',
        'price': 9900,
        'lo': 1500,
        'hi': 18000,
        'color': '#9aa9c6',
        'items': [
            ('P90 | Asiimov', 'SMG', 1500, 3000),
            ('Glock-18 | Vogue', 'Pistol', 1700, 3800),
            ('M4A4 | Neo-Noir', 'Rifle', 1900, 4500),
            ('AK-47 | Frontside Misty', 'Rifle', 2300, 5500),
            ('AWP | Neo-Noir', 'Sniper', 2700, 6500),
            ('Desert Eagle | Code Red', 'Pistol', 3200, 8000),
            ('AK-47 | The Empress', 'Rifle', 4000, 10000),
            ('M4A1-S | Hyper Beast', 'Rifle', 5000, 12500),
            ('USP-S | Kill Confirmed', 'Pistol', 6500, 15000),
            ('AK-47 | Vulcan', 'Rifle', 8500, 18000)
        ]
    },
    {
        'id': 'gold',
        'name': 'ЗОЛОТОЙ СЕЙФ',
        'emoji': '🥇',
        'price': 18900,
        'lo': 3500,
        'hi': 30000,
        'color': '#e7b85c',
        'items': [
            ('FAMAS | Commemoration', 'Rifle', 3500, 6500),
            ('AWP | Wildfire', 'Sniper', 4000, 8000),
            ('M4A4 | The Emperor', 'Rifle', 4800, 9500),
            ('AK-47 | Bloodsport', 'Rifle', 5500, 11000),
            ('Desert Eagle | Blaze', 'Pistol', 6500, 13000),
            ('AWP | Containment Breach', 'Sniper', 7500, 16000),
            ('M4A1-S | Golden Coil', 'Rifle', 9000, 19000),
            ('AK-47 | Fire Serpent', 'Rifle', 11000, 22000),
            ('★ Bayonet | Lore', 'Knife', 15000, 26000),
            ('★ Karambit | Doppler', 'Knife', 19000, 30000)
        ]
    },
    {
        'id': 'platinum',
        'name': 'ПЛАТИНОВЫЙ КОНТРАКТ',
        'emoji': '💠',
        'price': 33300,
        'lo': 6000,
        'hi': 60000,
        'color': '#6ed8e7',
        'items': [
            ('AWP | Hyper Beast', 'Sniper', 6000, 12000),
            ('AK-47 | Neon Rider', 'Rifle', 7000, 15000),
            ('M4A1-S | Printstream', 'Rifle', 8500, 18000),
            ('★ Shadow Daggers | Doppler', 'Knife', 10000, 22000),
            ('★ Gut Knife | Fade', 'Knife', 12000, 26000),
            ('★ Huntsman Knife | Slaughter', 'Knife', 15000, 32000),
            ('★ Bowie Knife | Doppler', 'Knife', 18000, 38000),
            ('★ Bayonet | Fade', 'Knife', 22000, 45000),
            ('★ Butterfly Knife | Crimson Web', 'Knife', 28000, 52000),
            ('★ Karambit | Fade', 'Knife', 35000, 60000)
        ]
    },
    {
        'id': 'diamond',
        'name': 'АЛМАЗНЫЙ УРОВЕНЬ',
        'emoji': '💎',
        'price': 77700,
        'lo': 15000,
        'hi': 130000,
        'color': '#67c9ff',
        'items': [
            ('★ Navaja Knife | Doppler', 'Knife', 15000, 30000),
            ('★ Ursus Knife | Marble Fade', 'Knife', 18000, 38000),
            ('★ Falchion Knife | Fade', 'Knife', 22000, 45000),
            ('★ Flip Knife | Doppler', 'Knife', 26000, 55000),
            ('★ Talon Knife | Tiger Tooth', 'Knife', 32000, 65000),
            ('★ M9 Bayonet | Lore', 'Knife', 40000, 80000),
            ('★ Butterfly Knife | Slaughter', 'Knife', 50000, 95000),
            ('★ Karambit | Doppler', 'Knife', 60000, 110000),
            ('★ Butterfly Knife | Fade', 'Knife', 75000, 120000),
            ('★ M9 Bayonet | Sapphire', 'Knife', 90000, 130000)
        ]
    },
    {
        'id': 'elite',
        'name': 'ЭЛИТНЫЙ ЛУТ',
        'emoji': '👑',
        'price': 99900,
        'lo': 25000,
        'hi': 200000,
        'color': '#e58bff',
        'items': [
            ('★ Specialist Gloves | Crimson Web', 'Gloves', 25000, 50000),
            ('★ Driver Gloves | King Snake', 'Gloves', 30000, 65000),
            ('★ Sport Gloves | Omega', 'Gloves', 38000, 80000),
            ('★ Butterfly Knife | Tiger Tooth', 'Knife', 45000, 95000),
            ('★ Karambit | Lore', 'Knife', 55000, 110000),
            ('★ M9 Bayonet | Gamma Doppler', 'Knife', 65000, 130000),
            ('★ Sport Gloves | Vice', 'Gloves', 80000, 150000),
            ('★ Butterfly Knife | Doppler Ruby', 'Knife', 95000, 170000),
            ('★ Karambit | Doppler Sapphire', 'Knife', 120000, 185000),
            ('★ Butterfly Knife | Doppler Sapphire', 'Knife', 140000, 200000)
        ]
    },
    {
        'id': 'jackpot',
        'name': 'ДЖЕКПОТ 777',
        'emoji': '🔥',
        'price': 300000,
        'lo': 70000,
        'hi': 600000,
        'color': '#ff6b7d',
        'items': [
            ('★ Sport Gloves | Pandora’s Box', 'Gloves', 70000, 140000),
            ('★ Specialist Gloves | Fade', 'Gloves', 85000, 170000),
            ('★ Butterfly Knife | Marble Fade', 'Knife', 100000, 200000),
            ('★ Karambit | Crimson Web', 'Knife', 120000, 240000),
            ('★ M9 Bayonet | Doppler Ruby', 'Knife', 145000, 290000),
            ('★ Butterfly Knife | Doppler Emerald', 'Knife', 170000, 340000),
            ('★ Karambit | Doppler Ruby', 'Knife', 200000, 390000),
            ('★ Sport Gloves | Vice', 'Gloves', 240000, 450000),
            ('★ Butterfly Knife | Fade', 'Knife', 300000, 520000),
            ('★ Karambit | Doppler Sapphire', 'Knife', 380000, 600000)
        ]
    }
]


# Реальные изображения кейсов берём из Steam Market по названию кейса.
CASE_IMAGE_MARKET_NAMES = {
    'starter': 'Prisma Case',
    'bronze': 'Clutch Case',
    'silver': 'Spectrum 2 Case',
    'gold': 'Fracture Case',
    'platinum': 'Operation Broken Fang Case',
    'diamond': 'Dreams & Nightmares Case',
    'elite': 'Recoil Case',
    'jackpot': 'Kilowatt Case',
    'promo': 'Revolution Case'
}

# Бесплатный кейс: отдельная карточка, открывается только промокодом.
CASES.append({
    'id': 'promo',
    'name': 'БЕСПЛАТНЫЙ ДРОП',
    'emoji': '🎁',
    'price': 0,
    'lo': 500,
    'hi': 20000,
    'color': '#ff2d73',
    'items': [
        ('Glock-18 | Vogue', 'Pistol', 500, 900),
        ('MAC-10 | Disco Tech', 'SMG', 650, 1200),
        ('MP9 | Starlight Protector', 'SMG', 800, 1500),
        ('AK-47 | Slate', 'Rifle', 1000, 2200),
        ('M4A1-S | Decimator', 'Rifle', 1200, 2800),
        ('USP-S | Printstream', 'Pistol', 1800, 4500),
        ('AWP | Atheris', 'Sniper', 2500, 6000),
        ('AK-47 | Neon Rider', 'Rifle', 3500, 8500),
        ('M4A1-S | Printstream', 'Rifle', 6000, 13000),
        ('AWP | Wildfire', 'Sniper', 9000, 20000)
    ]
})


# =========================================================
# STEAM И КАТАЛОГ ИЗОБРАЖЕНИЙ CS2
# =========================================================

STEAM_APP_ID = 730
STEAM_CURRENCY = 5
STEAM_COUNTRY = 'RU'

PRICE_CACHE_TTL = 100 * 365 * 24 * 60 * 60  # Успешный снимок цены фиксируется практически навсегда
IMAGE_CACHE_TTL = 12 * 60 * 60

STEAM_CATALOG_URL = (
    'https://raw.githubusercontent.com/ByMykel/CSGO-API/'
    'main/public/api/en/skins.json'
)

_steam_semaphore = asyncio.Semaphore(4)
_steam_lock = asyncio.Lock()
_steam_requests = []

_catalog_lock = asyncio.Lock()
_catalog_loaded_at = 0
_catalog_images = {}
_upgrade_population_task = None

WEIGHTS = [34, 22, 15, 10, 7, 5, 3, 2, 1.4, 0.6]


def normalize_item_name(name):
    name = str(name or '').strip()
    name = name.replace('Pandora’s Box', "Pandora's Box")
    name = re.sub(r'\s+', ' ', name)
    return name.casefold()


def market_hash_name(name, kind):
    clean = name.replace('Pandora’s Box', "Pandora's Box")

    clean = re.sub(
        r' Doppler (?:Ruby|Sapphire|Emerald)$',
        ' Doppler',
        clean
    )

    special = (
        'Doppler',
        'Fade',
        'Blaze',
        'Marble Fade',
        'Tiger Tooth',
        'Sapphire',
        'Emerald',
        'Gamma Doppler',
        'Lore'
    )

    wear = (
        'Factory New'
        if any(x in clean for x in special)
        else 'Field-Tested'
    )

    return f'{clean} ({wear})'


def fallback_value(item):
    name, kind, lo, hi = item
    return max(1, int(lo + (hi - lo) * 0.35))


def pick_item(case):
    item = random.choices(
        case['items'],
        weights=WEIGHTS,
        k=1
    )[0]

    name, kind, lo, hi = item

    floor = max(case['lo'], lo)
    ceiling = min(case['hi'], hi)

    value = random.randint(
        floor,
        max(floor, ceiling)
    )

    return {
        'name': name,
        'kind': kind,
        'value': value,
        'image': ''
    }


async def load_image_catalog(force=False):
    global _catalog_loaded_at
    global _catalog_images

    now = time.time()

    if (
        not force
        and _catalog_images
        and now - _catalog_loaded_at < IMAGE_CACHE_TTL
    ):
        return _catalog_images

    async with _catalog_lock:
        now = time.time()

        if (
            not force
            and _catalog_images
            and now - _catalog_loaded_at < IMAGE_CACHE_TTL
        ):
            return _catalog_images

        try:
            timeout = aiohttp.ClientTimeout(total=25)

            async with aiohttp.ClientSession(
                timeout=timeout,
                headers={'User-Agent': 'JAKONI-STARS/1.0'}
            ) as session:

                async with session.get(STEAM_CATALOG_URL) as resp:

                    if resp.status != 200:
                        return _catalog_images

                    data = await resp.json(content_type=None)

            if not isinstance(data, list):
                return _catalog_images

            images = {}

            for item in data:
                if not isinstance(item, dict):
                    continue

                hash_name = item.get('market_hash_name')
                image = item.get('image')

                if not hash_name or not image:
                    continue

                images[normalize_item_name(hash_name)] = image

                # Дополнительный ключ без износа.
                short_name = re.sub(
                    r'\s+\((Factory New|Minimal Wear|'
                    r'Field-Tested|Well-Worn|Battle-Scarred)\)$',
                    '',
                    hash_name
                )

                images.setdefault(
                    normalize_item_name(short_name),
                    image
                )

            if images:
                _catalog_images = images
                _catalog_loaded_at = time.time()

        except Exception:
            pass

    return _catalog_images


async def get_catalog_image(hash_name):
    images = await load_image_catalog()

    key = normalize_item_name(hash_name)

    image = images.get(key)

    if image:
        return image

    # Поиск без указания износа.
    short_name = re.sub(
        r'\s+\((Factory New|Minimal Wear|'
        r'Field-Tested|Well-Worn|Battle-Scarred)\)$',
        '',
        str(hash_name)
    )

    return images.get(normalize_item_name(short_name), '')


def parse_steam_price(value):
    if not value:
        return None

    raw = str(value).replace('\xa0', ' ').replace(' ', '')
    raw = re.sub(r'[^0-9,.]', '', raw)

    if not raw:
        return None

    if ',' in raw and '.' in raw:
        dec = ',' if raw.rfind(',') > raw.rfind('.') else '.'
        thousands = '.' if dec == ',' else ','
        raw = raw.replace(thousands, '').replace(dec, '.')

    elif ',' in raw or '.' in raw:
        sep = ',' if ',' in raw else '.'
        tail = raw.rsplit(sep, 1)[-1]

        if len(tail) in (1, 2):
            raw = raw.replace(sep, '.')
        else:
            raw = raw.replace(sep, '')

    try:
        amount = Decimal(raw)

        if amount <= 0:
            return None

        return int(amount * 100)

    except Exception:
        return None


async def steam_request_slot():
    async with _steam_lock:
        now = time.time()

        while _steam_requests and now - _steam_requests[0] >= 60:
            _steam_requests.pop(0)

        if len(_steam_requests) >= 18:
            await asyncio.sleep(
                max(
                    0.1,
                    60 - (now - _steam_requests[0]) + 0.1
                )
            )

            now = time.time()

            while _steam_requests and now - _steam_requests[0] >= 60:
                _steam_requests.pop(0)

        _steam_requests.append(time.time())


async def fetch_steam_image(session, hash_name):
    url = (
        f'https://steamcommunity.com/market/listings/'
        f'{STEAM_APP_ID}/{quote(hash_name, safe="")}'
    )

    try:
        async with session.get(
            url,
            headers={
                'User-Agent': 'Mozilla/5.0',
                'Accept-Language': 'en-US,en;q=0.9'
            },
            timeout=aiohttp.ClientTimeout(total=12)
        ) as resp:

            if resp.status != 200:
                return ''

            page = await resp.text(errors='ignore')

            match = re.search(
                r'<meta[^>]+property=["\']og:image["\']'
                r'[^>]+content=["\']([^"\']+)',
                page,
                re.I
            )

            if not match:
                match = re.search(
                    r'<meta[^>]+content=["\']([^"\']+)["\']'
                    r'[^>]+property=["\']og:image',
                    page,
                    re.I
                )

            return (
                match.group(1).replace('&amp;', '&')
                if match else ''
            )

    except Exception:
        return ''


async def get_steam_market_data(hash_name):
    now = time.time()

    async with aiosqlite.connect(DB_PATH) as con:
        cur = await con.execute(
            '''
            SELECT price_cents, price_text, image_url, fetched_at, success
            FROM steam_price_cache
            WHERE market_hash_name=?
            ''',
            (hash_name,)
        )

        row = await cur.fetchone()

    catalog_image = ''

    if not row or not row[2]:
        catalog_image = await get_catalog_image(hash_name)

    # Успешный кэш Steam.
    if row and row[4] and now - row[3] < PRICE_CACHE_TTL:
        image = row[2] or catalog_image

        if image and not row[2]:
            async with aiosqlite.connect(DB_PATH) as con:
                await con.execute(
                    '''
                    UPDATE steam_price_cache
                    SET image_url=?
                    WHERE market_hash_name=?
                    ''',
                    (image, hash_name)
                )
                await con.commit()

        return {
            'price_cents': row[0],
            'price_text': row[1],
            'image_url': image,
            'fetched_at': row[3],
            'success': True,
            'source': 'steam'
        }

    # Отрицательный кэш цены, но изображение всё равно доступно.
    if row and not row[4] and now - row[3] < 900:
        image = row[2] or catalog_image

        return {
            'price_cents': None,
            'price_text': 'Цена Steam пока недоступна',
            'image_url': image,
            'fetched_at': row[3],
            'success': False,
            'source': 'estimate'
        }

    async with _steam_semaphore:
        await steam_request_slot()

        try:
            timeout = aiohttp.ClientTimeout(total=15)

            async with aiohttp.ClientSession(
                timeout=timeout,
                headers={'User-Agent': 'Mozilla/5.0'}
            ) as session:

                params = {
                    'country': STEAM_COUNTRY,
                    'currency': str(STEAM_CURRENCY),
                    'appid': str(STEAM_APP_ID),
                    'market_hash_name': hash_name
                }

                async with session.get(
                    'https://steamcommunity.com/market/priceoverview/',
                    params=params
                ) as resp:

                    if resp.status != 200:
                        raise RuntimeError('Steam HTTP error')

                    data = await resp.json(content_type=None)

                if data.get('success') is not True:
                    raise RuntimeError('Steam price unavailable')

                price_text = (
                    data.get('lowest_price')
                    or data.get('median_price')
                    or ''
                )

                price_cents = parse_steam_price(price_text)

                if not price_cents:
                    raise RuntimeError('Invalid Steam price')

                image = (
                    catalog_image
                    or (row[2] if row and row[2] else '')
                )

                if not image:
                    image = await fetch_steam_image(
                        session,
                        hash_name
                    )

                fetched = time.time()

                async with aiosqlite.connect(DB_PATH) as con:
                    await con.execute(
                        '''
                        INSERT INTO steam_price_cache
                        (
                            market_hash_name,
                            price_cents,
                            price_text,
                            image_url,
                            fetched_at,
                            success
                        )
                        VALUES (?, ?, ?, ?, ?, 1)

                        ON CONFLICT(market_hash_name)
                        DO UPDATE SET
                            price_cents=excluded.price_cents,
                            price_text=excluded.price_text,
                            image_url=CASE
                                WHEN excluded.image_url=''
                                THEN steam_price_cache.image_url
                                ELSE excluded.image_url
                            END,
                            fetched_at=excluded.fetched_at,
                            success=1
                        ''',
                        (
                            hash_name,
                            price_cents,
                            price_text,
                            image,
                            fetched
                        )
                    )

                    await con.commit()

                return {
                    'price_cents': price_cents,
                    'price_text': price_text,
                    'image_url': image,
                    'fetched_at': fetched,
                    'success': True,
                    'source': 'steam'
                }

        except Exception:
            if row and row[0]:
                image = row[2] or catalog_image

                return {
                    'price_cents': row[0],
                    'price_text': row[1] or 'Кэш Steam',
                    'image_url': image,
                    'fetched_at': row[3],
                    'success': True,
                    'stale': True,
                    'source': 'steam_cache'
                }

            failed_at = time.time()

            async with aiosqlite.connect(DB_PATH) as con:
                await con.execute(
                    '''
                    INSERT INTO steam_price_cache
                    (
                        market_hash_name,
                        price_cents,
                        price_text,
                        image_url,
                        fetched_at,
                        success
                    )
                    VALUES (?, NULL, ?, ?, ?, 0)

                    ON CONFLICT(market_hash_name)
                    DO UPDATE SET
                        fetched_at=excluded.fetched_at,
                        success=0,
                        image_url=CASE
                            WHEN excluded.image_url=''
                            THEN steam_price_cache.image_url
                            ELSE excluded.image_url
                        END
                    ''',
                    (
                        hash_name,
                        'Цена Steam пока недоступна',
                        catalog_image,
                        failed_at
                    )
                )

                await con.commit()

            return {
                'price_cents': None,
                'price_text': 'Цена Steam пока недоступна',
                'image_url': catalog_image,
                'fetched_at': failed_at,
                'success': False,
                'source': 'estimate'
            }


async def item_market_record(item):
    name, kind, lo, hi = item

    hash_name = market_hash_name(name, kind)

    data = await get_steam_market_data(hash_name)

    # Image fallback: fetch the real Steam listing thumbnail by the exact market name.
    # This is independent of price availability, so a missing quote does not produce a gift placeholder.
    image_url = data.get('image_url', '') or ''
    if not image_url:
        try:
            timeout = aiohttp.ClientTimeout(total=12)
            async with aiohttp.ClientSession(timeout=timeout, headers={'User-Agent': 'Mozilla/5.0'}) as session:
                image_url = await fetch_steam_image(session, hash_name)
            if image_url:
                async with aiosqlite.connect(DB_PATH) as con:
                    await con.execute(
                        'UPDATE steam_price_cache SET image_url=? WHERE market_hash_name=?',
                        (image_url, hash_name)
                    )
                    await con.commit()
        except Exception:
            image_url = ''

    if data['success'] and data['price_cents']:
        value = int(data['price_cents'])
        price_text = data['price_text']
        source = data.get('source', 'steam')
    else:
        value = fallback_value(item)
        price_text = 'Оценка JAKONI'
        source = 'estimate'

    return {
        'name': name,
        'display_name': name,
        'kind': kind,
        'market_hash_name': hash_name,
        'price_cents': value,
        'price_text': price_text,
        'image_url': image_url,
        'fetched_at': data.get('fetched_at'),
        'success': data['success'],
        'price_source': source,
        'stale': data.get('stale', False),
        'chance_percent': 0
    }


# =========================================================
# TELEGRAM AUTH
# =========================================================

def verify_init_data(init_data: str):
    if not BOT_TOKEN or not init_data:
        raise HTTPException(
            401,
            'Открой JAKONI из Telegram'
        )

    data = dict(
        parse_qsl(
            init_data,
            keep_blank_values=True
        )
    )

    received = data.pop('hash', None)

    if not received:
        raise HTTPException(
            401,
            'Некорректная Telegram-сессия'
        )

    check = '\n'.join(
        f'{k}={v}'
        for k, v in sorted(data.items())
    )

    secret = hmac.new(
        b'WebAppData',
        BOT_TOKEN.encode(),
        hashlib.sha256
    ).digest()

    calculated = hmac.new(
        secret,
        check.encode(),
        hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(calculated, received):
        raise HTTPException(
            401,
            'Проверка Telegram не пройдена'
        )

    try:
        auth = int(data.get('auth_date', '0'))
        user = json.loads(data.get('user', '{}'))

    except Exception:
        raise HTTPException(
            401,
            'Повреждённые данные Telegram'
        )

    if (
        not auth
        or auth > time.time() + 60
        or time.time() - auth > 86400
    ):
        raise HTTPException(
            401,
            'Сессия устарела. Перезапусти Mini App.'
        )

    if not user.get('id'):
        raise HTTPException(
            401,
            'Пользователь Telegram не найден'
        )

    return user


async def authorized_user(
    x_telegram_init_data: str = Header(default='')
):
    return verify_init_data(x_telegram_init_data)


# =========================================================
# DATABASE STARTUP
# =========================================================

@app.on_event('startup')
async def startup():
    WEB_DIR.mkdir(parents=True, exist_ok=True)

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('''
            CREATE TABLE IF NOT EXISTS app_presence (
                user_id INTEGER PRIMARY KEY,
                last_seen REAL NOT NULL
            )
        ''')

        await con.execute('''
            CREATE TABLE IF NOT EXISTS drop_feed (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                display_name TEXT NOT NULL,
                item_name TEXT NOT NULL,
                item_value INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Безопасная миграция: только добавляем колонку.
        cur = await con.execute(
            'PRAGMA table_info(drop_feed)'
        )

        columns = {
            row[1]
            for row in await cur.fetchall()
        }

        if 'item_image' not in columns:
            await con.execute(
                '''
                ALTER TABLE drop_feed
                ADD COLUMN item_image TEXT NOT NULL DEFAULT ''
                '''
            )

        await con.execute('''
            CREATE TABLE IF NOT EXISTS user_inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                item_name TEXT NOT NULL,
                item_image TEXT NOT NULL DEFAULT '',
                value_cents INTEGER NOT NULL DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'available',
                source TEXT NOT NULL DEFAULT 'case',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        await con.execute('''CREATE TABLE IF NOT EXISTS battles (
            id TEXT PRIMARY KEY, creator_id INTEGER NOT NULL, case_id TEXT NOT NULL,
            rounds INTEGER NOT NULL, players_max INTEGER NOT NULL,
            entry_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'waiting',
            is_bot_battle INTEGER NOT NULL DEFAULT 0, created_at REAL NOT NULL,
            finished_at REAL NOT NULL DEFAULT 0, result_json TEXT NOT NULL DEFAULT '{}'
        )''')
        await con.execute('''CREATE TABLE IF NOT EXISTS battle_players (
            battle_id TEXT NOT NULL, user_id INTEGER NOT NULL, display_name TEXT NOT NULL,
            is_bot INTEGER NOT NULL DEFAULT 0, total_value_cents INTEGER NOT NULL DEFAULT 0,
            drops_json TEXT NOT NULL DEFAULT '[]', joined_at REAL NOT NULL,
            PRIMARY KEY(battle_id,user_id)
        )''')
        await con.execute('CREATE INDEX IF NOT EXISTS idx_battles_status_created ON battles(status,created_at)')

        await con.execute('''
            CREATE TABLE IF NOT EXISTS user_settings (
                user_id INTEGER PRIMARY KEY,
                steam_trade_url TEXT NOT NULL DEFAULT ''
            )
        ''')

        await con.execute('''
            CREATE TABLE IF NOT EXISTS steam_price_cache (
                market_hash_name TEXT PRIMARY KEY,
                price_cents INTEGER,
                price_text TEXT,
                image_url TEXT NOT NULL DEFAULT '',
                fetched_at REAL NOT NULL,
                success INTEGER NOT NULL DEFAULT 0
            )
        ''')

        await con.execute('''
            CREATE TABLE IF NOT EXISTS game_sessions (
                id TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                stake INTEGER NOT NULL,
                mines INTEGER NOT NULL,
                mine_cells TEXT NOT NULL,
                revealed TEXT NOT NULL DEFAULT '[]',
                status TEXT NOT NULL DEFAULT 'active',
                created_at REAL NOT NULL
            )
        ''')

        await con.execute("""
            CREATE TABLE IF NOT EXISTS app_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                reward_cents INTEGER NOT NULL DEFAULT 0,
                active INTEGER NOT NULL DEFAULT 1
            )
        """)
        await con.execute("""
            CREATE TABLE IF NOT EXISTS task_claims (
                user_id INTEGER NOT NULL,
                task_id INTEGER NOT NULL,
                claimed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY(user_id, task_id)
            )
        """)
        await con.execute("""
            CREATE TABLE IF NOT EXISTS race_prizes (
                place INTEGER PRIMARY KEY,
                reward_cents INTEGER NOT NULL DEFAULT 0
            )
        """)


        await con.execute("""
            CREATE TABLE IF NOT EXISTS promo_codes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT NOT NULL UNIQUE,
                max_uses INTEGER NOT NULL DEFAULT 1,
                used_count INTEGER NOT NULL DEFAULT 0,
                active INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await con.execute("""
            CREATE TABLE IF NOT EXISTS promo_redemptions (
                promo_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                redeemed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY(promo_id, user_id)
            )
        """)

        await con.execute("""
            CREATE TABLE IF NOT EXISTS upgrade_catalog (
                market_hash_name TEXT PRIMARY KEY,
                display_name TEXT NOT NULL,
                image_url TEXT NOT NULL DEFAULT '',
                price_cents INTEGER NOT NULL,
                price_text TEXT NOT NULL DEFAULT 'Steam Market snapshot',
                fetched_at REAL NOT NULL
            )
        """)

        # Миграция старых заданий без потери данных.
        cur = await con.execute('PRAGMA table_info(app_tasks)')
        task_columns = {row[1] for row in await cur.fetchall()}
        if 'task_type' not in task_columns:
            await con.execute("ALTER TABLE app_tasks ADD COLUMN task_type TEXT NOT NULL DEFAULT 'manual'")
        if 'channel_username' not in task_columns:
            await con.execute("ALTER TABLE app_tasks ADD COLUMN channel_username TEXT NOT NULL DEFAULT ''")

        # Создаём строки призов, чтобы админ всегда видел все 10 мест.
        for place in range(1, 11):
            await con.execute(
                'INSERT OR IGNORE INTO race_prizes(place,reward_cents) VALUES(?,?)',
                (place, 0)
            )

        await con.execute('''
            CREATE TABLE IF NOT EXISTS game_actions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                game TEXT NOT NULL,
                amount INTEGER NOT NULL,
                detail TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        await con.commit()

    # Первичное заполнение каталога CS2: цены задаются локально и фиксируются в SQLite.
    global _upgrade_population_task
    if _upgrade_population_task is None or _upgrade_population_task.done():
        _upgrade_population_task = asyncio.create_task(populate_upgrade_catalog())


# =========================================================
# MAIN
# =========================================================

class BattleCreate(BaseModel):
    case_id: str
    players: int = 2
    rounds: int = 1


async def _battle_user_name(con, uid, telegram_user=None):
    cur = await con.execute('SELECT first_name, username FROM users WHERE user_id=?', (uid,))
    row = await cur.fetchone()
    if row:
        return (row[0] or row[1] or f'Игрок {uid}')[:32]
    return ((telegram_user or {}).get('first_name') or f'Игрок {uid}')[:32]


async def _battle_finish(con, battle_id):
    cur = await con.execute('SELECT entry_cents, status FROM battles WHERE id=?', (battle_id,))
    br = await cur.fetchone()
    if not br or br[1] != 'waiting':
        return
    cur = await con.execute('SELECT user_id,display_name,is_bot FROM battle_players WHERE battle_id=? ORDER BY joined_at', (battle_id,))
    players = await cur.fetchall()
    cur = await con.execute('SELECT players_max FROM battles WHERE id=?', (battle_id,))
    max_players = (await cur.fetchone())[0]
    if len(players) < max_players:
        return
    cur = await con.execute('SELECT case_id,rounds FROM battles WHERE id=?', (battle_id,))
    case_id, rounds = await cur.fetchone()
    case = next((x for x in CASES if x['id'] == case_id), None)
    if not case:
        raise HTTPException(400, 'Кейс больше недоступен')
    results=[]
    for uid,name,is_bot in players:
        drops=[]; total=0
        for _ in range(rounds):
            item=pick_item(case)
            value=int(item['value'])
            total += value
            drops.append({'name':item['name'],'kind':item.get('kind',''),'value_cents':value,'image':item.get('image','')})
        await con.execute('UPDATE battle_players SET total_value_cents=?, drops_json=? WHERE battle_id=? AND user_id=?', (total,json.dumps(drops,ensure_ascii=False),battle_id,uid))
        results.append({'user_id':uid,'name':name,'is_bot':bool(is_bot),'total_value_cents':total,'drops':drops})
    # Deterministic tie handling: split net prize equally among tied winners.
    best=max(x['total_value_cents'] for x in results)
    winners=[x for x in results if x['total_value_cents']==best]
    pool=int(br[0])*int(rounds)*len(players)
    net=pool*93//100
    share=net//len(winners)
    for winner in winners:
        if not winner['is_bot']:
            await con.execute('UPDATE users SET balance_cents=balance_cents+?, total_earned_cents=total_earned_cents+? WHERE user_id=?', (share,share,winner['user_id']))
            await con.execute('INSERT INTO ledger(user_id,amount_cents,reason,unique_key) VALUES(?,?,?,?)', (winner['user_id'],share,'battle_win',f'battle:{battle_id}:{winner["user_id"]}'))
    result={'players':results,'winner_ids':[x['user_id'] for x in winners],'pool_cents':pool,'commission_cents':pool-net,'payout_cents':net,'tie':len(winners)>1}
    await con.execute("UPDATE battles SET status='finished',finished_at=?,result_json=? WHERE id=?", (time.time(),json.dumps(result,ensure_ascii=False),battle_id))


@app.get('/api/battles')
async def battles_list(user=Depends(authorized_user)):
    async with aiosqlite.connect(DB_PATH) as con:
        # Незавершённые комнаты старше 30 минут закрываются, входные суммы возвращаются.
        await con.execute('BEGIN IMMEDIATE')
        cur=await con.execute("SELECT id FROM battles WHERE status='waiting' AND created_at<?", (time.time()-1800,))
        expired=[x[0] for x in await cur.fetchall()]
        for expired_id in expired:
            cur=await con.execute('SELECT user_id FROM battle_players WHERE battle_id=? AND is_bot=0',(expired_id,))
            for (player_id,) in await cur.fetchall():
                cur2=await con.execute('SELECT entry_cents,rounds FROM battles WHERE id=?',(expired_id,))
                entry,rounds=await cur2.fetchone(); refund=int(entry)*int(rounds)
                cur2=await con.execute('SELECT 1 FROM ledger WHERE unique_key=?',(f'battle:{expired_id}:refund:{player_id}',))
                if not await cur2.fetchone():
                    await con.execute('UPDATE users SET balance_cents=balance_cents+? WHERE user_id=?',(refund,player_id))
                    await con.execute('INSERT INTO ledger(user_id,amount_cents,reason,unique_key) VALUES(?,?,?,?)',(player_id,refund,'battle_refund',f'battle:{expired_id}:refund:{player_id}'))
            await con.execute("UPDATE battles SET status='expired',finished_at=? WHERE id=?",(time.time(),expired_id))
        await con.commit()
        con.row_factory=aiosqlite.Row
        cur=await con.execute("SELECT id,case_id,rounds,players_max,entry_cents,created_at FROM battles WHERE status='waiting' AND is_bot_battle=0 ORDER BY created_at DESC LIMIT 30")
        rooms=[dict(x) for x in await cur.fetchall()]
        for room in rooms:
            cur=await con.execute('SELECT COUNT(*) FROM battle_players WHERE battle_id=?',(room['id'],))
            room['joined']=(await cur.fetchone())[0]
            room['case_name']=next((x['name'] for x in CASES if x['id']==room['case_id']),room['case_id'])
    return {'rooms':rooms,'commission_percent':7}


@app.post('/api/battles/create')
async def battle_create(data: BattleCreate, user=Depends(authorized_user)):
    uid=int(user['id']); players=int(data.players); rounds=int(data.rounds)
    if players not in (2,3,4) or rounds not in (1,2,3):
        raise HTTPException(400,'Выбери 2–4 игроков и 1–3 раунда')
    case=next((x for x in CASES if x['id']==data.case_id),None)
    if not case or case['price']<=0:
        raise HTTPException(400,'Этот кейс нельзя использовать в батле')
    cost=int(case['price'])
    battle_id=secrets.token_urlsafe(9)
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('BEGIN IMMEDIATE')
        cur=await con.execute('SELECT balance_cents FROM users WHERE user_id=?',(uid,)); row=await cur.fetchone()
        total=cost*rounds
        if not row or int(row[0])<total: raise HTTPException(400,'Недостаточно средств для входа в батл')
        await con.execute('UPDATE users SET balance_cents=balance_cents-? WHERE user_id=?',(total,uid))
        await con.execute('INSERT INTO ledger(user_id,amount_cents,reason,unique_key) VALUES(?,?,?,?)',(uid,-total,'battle_entry',f'battle:{battle_id}:entry:{uid}'))
        await con.execute("INSERT INTO battles(id,creator_id,case_id,rounds,players_max,entry_cents,status,is_bot_battle,created_at) VALUES(?,?,?,?,?,?,'waiting',0,?)",(battle_id,uid,data.case_id,rounds,players,cost,time.time()))
        name=await _battle_user_name(con,uid,user)
        await con.execute("INSERT INTO battle_players(battle_id,user_id,display_name,is_bot,total_value_cents,drops_json,joined_at) VALUES(?,?,?,0,0,'[]',?)",(battle_id,uid,name,time.time()))
        await con.commit()
    return {'battle_id':battle_id,'status':'waiting'}


@app.post('/api/battles/{battle_id}/join')
async def battle_join(battle_id: str,user=Depends(authorized_user)):
    uid=int(user['id'])
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('BEGIN IMMEDIATE')
        cur=await con.execute('SELECT case_id,rounds,players_max,entry_cents,status FROM battles WHERE id=? AND is_bot_battle=0',(battle_id,)); b=await cur.fetchone()
        if not b or b[4]!='waiting': raise HTTPException(404,'Батл уже недоступен')
        cur=await con.execute('SELECT COUNT(*) FROM battle_players WHERE battle_id=?',(battle_id,)); count=(await cur.fetchone())[0]
        if count>=b[2]: raise HTTPException(400,'В батле уже нет мест')
        cur=await con.execute('SELECT 1 FROM battle_players WHERE battle_id=? AND user_id=?',(battle_id,uid))
        if await cur.fetchone(): raise HTTPException(400,'Ты уже участвуешь')
        total=int(b[3])*int(b[1]); cur=await con.execute('SELECT balance_cents FROM users WHERE user_id=?',(uid,)); row=await cur.fetchone()
        if not row or int(row[0])<total: raise HTTPException(400,'Недостаточно средств')
        await con.execute('UPDATE users SET balance_cents=balance_cents-? WHERE user_id=?',(total,uid))
        await con.execute('INSERT INTO ledger(user_id,amount_cents,reason,unique_key) VALUES(?,?,?,?)',(uid,-total,'battle_entry',f'battle:{battle_id}:entry:{uid}'))
        name=await _battle_user_name(con,uid,user)
        await con.execute("INSERT INTO battle_players(battle_id,user_id,display_name,is_bot,total_value_cents,drops_json,joined_at) VALUES(?,?,?,0,0,'[]',?)",(battle_id,uid,name,time.time()))
        await _battle_finish(con,battle_id)
        await con.commit()
    return {'ok':True,'status':'joined'}


@app.post('/api/battles/bot')
async def battle_vs_bot(data: BattleCreate,user=Depends(authorized_user)):
    uid=int(user['id']); players=int(data.players); rounds=int(data.rounds)
    if players not in (2,3,4) or rounds not in (1,2,3): raise HTTPException(400,'Неверные параметры батла')
    case=next((x for x in CASES if x['id']==data.case_id),None)
    if not case or case['price']<=0: raise HTTPException(400,'Недоступный кейс')
    bid=secrets.token_urlsafe(9); cost=int(case['price']); total=cost*rounds
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('BEGIN IMMEDIATE')
        cur=await con.execute('SELECT balance_cents FROM users WHERE user_id=?',(uid,)); row=await cur.fetchone()
        if not row or int(row[0])<total: raise HTTPException(400,'Недостаточно средств')
        await con.execute('UPDATE users SET balance_cents=balance_cents-? WHERE user_id=?',(total,uid))
        await con.execute('INSERT INTO ledger(user_id,amount_cents,reason,unique_key) VALUES(?,?,?,?)',(uid,-total,'battle_entry',f'battle:{bid}:entry:{uid}'))
        await con.execute("INSERT INTO battles(id,creator_id,case_id,rounds,players_max,entry_cents,status,is_bot_battle,created_at) VALUES(?,?,?,?,?,?,'waiting',1,?)",(bid,uid,data.case_id,rounds,players,cost,time.time()))
        name=await _battle_user_name(con,uid,user)
        await con.execute("INSERT INTO battle_players(battle_id,user_id,display_name,is_bot,total_value_cents,drops_json,joined_at) VALUES(?,?,?,0,0,'[]',?)",(bid,uid,name,time.time()))
        for n in range(players-1):
            bot_id=-(n+1)
            await con.execute("INSERT INTO battle_players(battle_id,user_id,display_name,is_bot,total_value_cents,drops_json,joined_at) VALUES(?,?,?,1,0,'[]',?)",(bid,bot_id,['JAKONI BOT','Shadow','Rival'][n],time.time()+n+1))
        await _battle_finish(con,bid)
        await con.commit()
        cur=await con.execute('SELECT result_json FROM battles WHERE id=?',(bid,)); result=json.loads((await cur.fetchone())[0])
    return {'battle_id':bid,'status':'finished','result':result}


@app.get('/api/battles/{battle_id}')
async def battle_detail(battle_id: str,user=Depends(authorized_user)):
    async with aiosqlite.connect(DB_PATH) as con:
        cur=await con.execute('SELECT status,case_id,rounds,players_max,entry_cents,result_json FROM battles WHERE id=?',(battle_id,)); b=await cur.fetchone()
        if not b: raise HTTPException(404,'Батл не найден')
        cur=await con.execute('SELECT user_id,display_name,is_bot,total_value_cents,drops_json FROM battle_players WHERE battle_id=? ORDER BY joined_at',(battle_id,))
        rows=await cur.fetchall()
    return {'battle_id':battle_id,'status':b[0],'case_id':b[1],'rounds':b[2],'players_max':b[3],'entry_cents':b[4],'players':[{'user_id':x[0],'name':x[1],'is_bot':bool(x[2]),'total_value_cents':x[3],'drops':json.loads(x[4] or '[]')} for x in rows],'result':json.loads(b[5] or '{}')}


@app.get('/')
async def index():
    return FileResponse(
        WEB_DIR / 'index.html'
    )


# =========================================================
# USER PROFILE
# =========================================================

@app.get('/api/me')
async def me(user=Depends(authorized_user)):
    uid = int(user['id'])

    async with aiosqlite.connect(DB_PATH) as con:

        cur = await con.execute(
            '''
            SELECT
                balance_cents,
                total_earned_cents,
                created_at,
                is_active
            FROM users
            WHERE user_id=?
            ''',
            (uid,)
        )

        row = await cur.fetchone()

        if not row:
            raise HTTPException(
                404,
                'Сначала открой бота и нажми /start'
            )

        bal, earned, created, active = row

        cur = await con.execute(
            '''
            SELECT COUNT(*)
            FROM users
            WHERE referrer_id=? AND is_active=1
            ''',
            (uid,)
        )

        refs = (await cur.fetchone())[0]

        cur = await con.execute(
            '''
            SELECT COUNT(*)
            FROM orders
            WHERE user_id=?
            ''',
            (uid,)
        )

        orders = (await cur.fetchone())[0]

        cur = await con.execute(
            '''
            SELECT amount_cents, reason, created_at
            FROM ledger
            WHERE user_id=?
            ORDER BY id DESC
            LIMIT 10
            ''',
            (uid,)
        )

        hist = await cur.fetchall()

        cur = await con.execute(
            '''
            SELECT steam_trade_url
            FROM user_settings
            WHERE user_id=?
            ''',
            (uid,)
        )

        st = await cur.fetchone()

    return {
        'id': uid,
        'is_admin': uid == 1001346082,
        'name': user.get('first_name', 'Участник'),
        'balance_cents': bal,
        'earned_cents': earned,
        'is_active': bool(active),
        'referrals': refs,
        'orders': orders,
        'steam_trade_url': st[0] if st else '',
        'referral_link': (
            f'https://t.me/{BOT_USERNAME}?start={uid}'
            if BOT_USERNAME else ''
        ),
        'history': [
            {
                'amount_cents': a,
                'reason': r,
                'created_at': d
            }
            for a, r, d in hist
        ]
    }


# =========================================================
# CASES
# =========================================================

@app.get('/api/cases')
async def cases(user=Depends(authorized_user)):
    async def case_card(c):
        image = ''
        market_name = CASE_IMAGE_MARKET_NAMES.get(c['id'], '')
        if market_name:
            try:
                market = await get_steam_market_data(market_name)
                image = market.get('image_url', '') if market else ''
            except Exception:
                image = ''
        return {
            'id': c['id'],
            'name': c['name'],
            'emoji': c['emoji'],
            'price_cents': c['price'],
            'color': c['color'],
            'items_count': len(c['items']),
            'image_url': image,
            'promo_only': c['id'] == 'promo'
        }
    return {'cases': await asyncio.gather(*(case_card(c) for c in CASES))}


@app.get('/api/cases/{case_id}')
async def case_detail(
    case_id: str,
    user=Depends(authorized_user)
):
    case = next(
        (c for c in CASES if c['id'] == case_id),
        None
    )

    if not case:
        raise HTTPException(
            404,
            'Кейс не найден'
        )

    records = await asyncio.gather(
        *(
            item_market_record(x)
            for x in case['items']
        )
    )

    prices = [
        x['price_cents']
        for x in records
    ]

    for i, record in enumerate(records):
        record['chance_percent'] = WEIGHTS[i]

    return {
        'case': {
            'id': case['id'],
            'name': case['name'],
            'emoji': case['emoji'],
            'price_cents': case['price'],
            'color': case['color'],
            'min_cents': (
                min(prices)
                if prices else case['lo']
            ),
            'max_cents': (
                max(prices)
                if prices else case['hi']
            )
        },
        'items': records
    }


@app.post('/api/cases/open')
async def open_case(
    payload: dict,
    user=Depends(authorized_user)
):
    uid = int(user['id'])
    cid = str(payload.get('case_id', ''))

    case = next(
        (c for c in CASES if c['id'] == cid),
        None
    )

    if not case:
        raise HTTPException(
            404,
            'Кейс не найден'
        )

    if cid == 'promo':
        raise HTTPException(400, 'Бесплатный кейс открывается только по промокоду')

    # Результат определяется сервером.
    drop = pick_item(case)

    hash_name = market_hash_name(
        drop['name'],
        drop['kind']
    )

    market = await get_steam_market_data(hash_name)

    if market['success'] and market['price_cents']:
        value = int(market['price_cents'])
        price_source = market.get('source', 'steam')
        price_text = market['price_text']
        image = market.get('image_url', '')

    else:
        value = drop['value']
        price_source = 'estimate'
        price_text = 'Оценка JAKONI'
        image = market.get('image_url', '')

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('BEGIN IMMEDIATE')

        cur = await con.execute(
            '''
            SELECT balance_cents
            FROM users
            WHERE user_id=? AND is_active=1
            ''',
            (uid,)
        )

        row = await cur.fetchone()

        if not row:
            await con.rollback()
            raise HTTPException(
                403,
                'Аккаунт не активен или не найден'
            )

        if row[0] < case['price']:
            await con.rollback()
            raise HTTPException(
                400,
                'Недостаточно JAKONI Stars для открытия кейса'
            )

        await con.execute(
            '''
            UPDATE users
            SET balance_cents=balance_cents-?
            WHERE user_id=?
            ''',
            (case['price'], uid)
        )

        await con.execute(
            '''
            INSERT INTO ledger(
                user_id,
                amount_cents,
                reason
            )
            VALUES(?,?,?)
            ''',
            (
                uid,
                -case['price'],
                f"Открытие кейса {case['name']}"
            )
        )

        cur = await con.execute(
            '''
            INSERT INTO user_inventory
            (
                user_id,
                item_name,
                item_image,
                value_cents,
                status,
                source
            )
            VALUES(?,?,?,?,?,?)
            ''',
            (
                uid,
                hash_name,
                image,
                value,
                'available',
                f"case:{case['id']}:{price_source}"
            )
        )

        item_id = cur.lastrowid

        await con.execute(
            '''
            INSERT INTO drop_feed
            (
                user_id,
                display_name,
                item_name,
                item_value,
                item_image
            )
            VALUES(?,?,?,?,?)
            ''',
            (
                uid,
                user.get('first_name', 'Игрок'),
                drop['name'],
                value,
                image
            )
        )

        await con.execute(
            '''
            INSERT INTO game_actions(
                user_id,
                game,
                amount,
                detail
            )
            VALUES(?,?,?,?)
            ''',
            (
                uid,
                'case',
                -case['price'],
                json.dumps(
                    {
                        'case': cid,
                        'item': drop['name'],
                        'value': value,
                        'price_source': price_source
                    },
                    ensure_ascii=False
                )
            )
        )

        await con.commit()

    return {
        'ok': True,
        'item': {
            'id': item_id,
            'name': drop['name'],
            'kind': drop['kind'],
            'market_hash_name': hash_name,
            'value_cents': value,
            'image_url': image,
            'price_source': price_source,
            'price_text': price_text
        },
        'balance_cents': row[0] - case['price']
    }


# =========================================================
# INVENTORY
# =========================================================

@app.get('/api/inventory')
async def inventory(user=Depends(authorized_user)):
    async with aiosqlite.connect(DB_PATH) as con:

        cur = await con.execute(
            '''
            SELECT
                id,
                item_name,
                item_image,
                value_cents,
                status,
                created_at
            FROM user_inventory
            WHERE user_id=? AND status IN ('available','withdraw_requested')
            ORDER BY id DESC
            LIMIT 100
            ''',
            (int(user['id']),)
        )

        rows = await cur.fetchall()

    # Подставляем изображения старым предметам,
    # у которых ранее image_url был пустым.
    items = []

    for i, n, img, v, s, d in rows:

        if not img:
            img = await get_catalog_image(n)

            if img:
                async with aiosqlite.connect(DB_PATH) as con:
                    await con.execute(
                        '''
                        UPDATE user_inventory
                        SET item_image=?
                        WHERE id=? AND item_image=''
                        ''',
                        (img, i)
                    )
                    await con.commit()

        items.append({
            'id': i,
            'name': n,
            'image': img,
            'value_cents': v,
            'status': s,
            'created_at': d
        })

    return {
        'items': items
    }


# =========================================================
# LIVE FEED
# =========================================================

@app.get('/api/live')
async def live(user=Depends(authorized_user)):
    now = time.time()

    async with aiosqlite.connect(DB_PATH) as con:

        cur = await con.execute(
            '''
            SELECT COUNT(*)
            FROM app_presence
            WHERE last_seen>=?
            ''',
            (now - 90,)
        )

        online = (await cur.fetchone())[0]

        cur = await con.execute(
            '''
            SELECT
                display_name,
                item_name,
                item_value,
                created_at,
                item_image
            FROM drop_feed
            ORDER BY id DESC
            LIMIT 30
            '''
        )

        rows = await cur.fetchall()

    drops = []

    for n, i, v, d, img in rows:

        if not img:
            img = await get_catalog_image(i)

        drops.append({
            'name': n,
            'item': i,
            'value': v,
            'created_at': d,
            'image': img
        })

    return {
        'online': online,
        'drops': drops
    }


@app.post('/api/presence')
async def presence(user=Depends(authorized_user)):
    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute(
            '''
            INSERT INTO app_presence(
                user_id,
                last_seen
            )
            VALUES(?,?)

            ON CONFLICT(user_id)
            DO UPDATE SET
                last_seen=excluded.last_seen
            ''',
            (
                int(user['id']),
                time.time()
            )
        )

        await con.commit()

    return {
        'ok': True
    }


# =========================================================
# FIXED 200-SKIN UPGRADE CATALOG
# =========================================================
async def populate_upgrade_catalog():
    # Build and persist exactly 130 CS2 targets. Prices are assigned locally once;
    # no per-item Steam Market price requests are made.
    try:
        async with aiosqlite.connect(DB_PATH) as con:
            cur = await con.execute('SELECT COUNT(*) FROM upgrade_catalog')
            count = int((await cur.fetchone())[0])
            if count == 130:
                return
            await con.execute('DELETE FROM upgrade_catalog')
            await con.commit()
        timeout = aiohttp.ClientTimeout(total=35)
        async with aiohttp.ClientSession(timeout=timeout, headers={'User-Agent':'JAKONI-UP/1.0'}) as session:
            async with session.get(STEAM_CATALOG_URL) as resp:
                if resp.status != 200:
                    raise RuntimeError(f'CS2 dataset HTTP {resp.status}')
                rows = await resp.json(content_type=None)
        candidates, seen = [], set()
        if isinstance(rows, list):
            for row in rows:
                if not isinstance(row, dict):
                    continue
                name = str(row.get('market_hash_name') or row.get('name') or '').strip()
                image = str(row.get('image') or '').strip()
                if not name or not image or name in seen or '(Souvenir' in name or '(StatTrak™' in name:
                    continue
                seen.add(name)
                display = re.sub(r'\s+\((Factory New|Minimal Wear|Field-Tested|Well-Worn|Battle-Scarred)\)$', '', name)
                candidates.append((name, display, image))
        if len(candidates) < 130:
            raise RuntimeError(f'Only {len(candidates)} CS2 skins available')
        random.SystemRandom().shuffle(candidates)
        now = time.time()
        async with aiosqlite.connect(DB_PATH) as con:
            for name, display, image in candidates[:130]:
                fixed_price = random.SystemRandom().randint(500, 600000)
                await con.execute('''
                    INSERT OR REPLACE INTO upgrade_catalog
                    (market_hash_name,display_name,image_url,price_cents,price_text,fetched_at)
                    VALUES(?,?,?,?,?,?)
                ''', (name, display, image, fixed_price, f'{fixed_price/100:.2f} ⭐ · фиксированная цена', now))
            await con.commit()
        print('[JAKONI] Fixed 130 CS2 upgrade targets loaded.')
    except asyncio.CancelledError:
        raise
    except Exception as exc:
        print(f'[JAKONI] upgrade catalogue initialization failed: {exc}')


# =========================================================
# UPGRADE TARGETS
# =========================================================

@app.get('/api/upgrade/targets')
async def upgrade_targets(user=Depends(authorized_user)):
    async with aiosqlite.connect(DB_PATH) as con:
        cur = await con.execute('''
            SELECT market_hash_name, display_name, price_cents, price_text, image_url
            FROM upgrade_catalog
            ORDER BY price_cents ASC
        ''')
        rows = await cur.fetchall()
        cur = await con.execute('SELECT COUNT(*) FROM upgrade_catalog')
        count = int((await cur.fetchone())[0])
    global _upgrade_population_task
    if count != 130 and (_upgrade_population_task is None or _upgrade_population_task.done()):
        _upgrade_population_task = asyncio.create_task(populate_upgrade_catalog())
    return {
        'targets': [{
            'name': r[0], 'display_name': r[1], 'value_cents': r[2],
            'price_text': r[3], 'image_url': r[4], 'price_source': 'fixed_catalog'
        } for r in rows],
        'catalog_count': count,
        'catalog_goal': 130,
        'catalog_loading': count != 130
    }


# =========================================================
# UPGRADE
# =========================================================

@app.post('/api/upgrade')
async def upgrade(
    payload: dict,
    user=Depends(authorized_user)
):
    uid = int(user['id'])

    src = int(payload.get('item_id', 0))
    target = str(payload.get('target_name', ''))

    async with aiosqlite.connect(DB_PATH) as con:
        cur = await con.execute(
            'SELECT display_name, price_cents, image_url FROM upgrade_catalog WHERE market_hash_name=?',
            (target,)
        )
        target_item = await cur.fetchone()

    if not target_item:
        raise HTTPException(404, 'Целевой предмет не найден в зафиксированном каталоге')

    # Используем неизменяемый снимок Steam из upgrade_catalog.
    target_display_name = target_item[0]
    target_value = int(target_item[1])
    image = target_item[2] or ''
    price_source = 'fixed_catalog'

    if target_value < 500 or target_value > 600000:
        raise HTTPException(
            400,
            'Для апгрейда доступны цели стоимостью от 5 до 6000 JAKONI Stars'
        )

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('BEGIN IMMEDIATE')

        cur = await con.execute(
            '''
            SELECT
                id,
                item_name,
                value_cents
            FROM user_inventory
            WHERE id=?
            AND user_id=?
            AND status='available'
            ''',
            (src, uid)
        )

        item = await cur.fetchone()

        if not item:
            await con.rollback()

            raise HTTPException(
                404,
                'Предмет не найден или уже использован'
            )

        chance = max(
            1,
            min(
                90,
                int(
                    item[2] * 0.90 * 100 /
                    target_value
                )
            )
        )

        # Результат определяется только сервером.
        win = secrets.randbelow(10000) < chance * 100

        await con.execute(
            '''
            UPDATE user_inventory
            SET status='consumed'
            WHERE id=?
            ''',
            (src,)
        )

        new_id = None

        if win:

            cur = await con.execute(
                '''
                INSERT INTO user_inventory
                (
                    user_id,
                    item_name,
                    item_image,
                    value_cents,
                    status,
                    source
                )
                VALUES(?,?,?,?,?,?)
                ''',
                (
                    uid,
                    target,
                    image,
                    target_value,
                    'available',
                    f'upgrade:{price_source}'
                )
            )

            new_id = cur.lastrowid

            await con.execute(
                '''
                INSERT INTO drop_feed
                (
                    user_id,
                    display_name,
                    item_name,
                    item_value,
                    item_image
                )
                VALUES(?,?,?,?,?)
                ''',
                (
                    uid,
                    user.get('first_name', 'Игрок'),
                    target_item[0],
                    target_value,
                    image
                )
            )

        await con.execute(
            '''
            INSERT INTO game_actions(
                user_id,
                game,
                amount,
                detail
            )
            VALUES(?,?,?,?)
            ''',
            (
                uid,
                'upgrade',
                0,
                json.dumps(
                    {
                        'source': item[1],
                        'target': target,
                        'chance': chance,
                        'win': win,
                        'price_source': price_source
                    },
                    ensure_ascii=False
                )
            )
        )

        await con.commit()

    target_result = None

    if win:
        target_result = {
            'id': new_id,
            'name': target,
            'display_name': target_display_name,
            'image_url': image,
            'value_cents': target_value,
            'price_source': price_source
        }

    return {
        'ok': True,
        'win': win,
        'chance': chance,
        'target': target if win else None,
        'target_item': target_result,
        'item_id': new_id,
        'price_source': price_source,
        'message': (
            'Апгрейд успешен!'
            if win
            else 'Не повезло — предмет потерян.'
        )
    }


# =========================================================
# MINES
# =========================================================

@app.post('/api/mines/start')
async def mines_start(
    payload: dict,
    user=Depends(authorized_user)
):
    uid = int(user['id'])

    stake = int(payload.get('stake', 0))
    mines = int(payload.get('mines', 3))

    if (
        stake < 100
        or stake > 100000
        or mines < 2
        or mines > 24
    ):
        raise HTTPException(
            400,
            'Ставка: от 1 до 1000 ⭐. Мин: от 2 до 24.'
        )

    sid = secrets.token_urlsafe(12)

    cells = secrets.SystemRandom().sample(
        range(25),
        mines
    )

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('BEGIN IMMEDIATE')

        cur = await con.execute(
            '''
            SELECT balance_cents
            FROM users
            WHERE user_id=? AND is_active=1
            ''',
            (uid,)
        )

        row = await cur.fetchone()

        if not row:
            await con.rollback()

            raise HTTPException(
                403,
                'Аккаунт не активен'
            )

        if row[0] < stake:
            await con.rollback()

            raise HTTPException(
                400,
                'Недостаточно JAKONI Stars'
            )

        await con.execute(
            '''
            UPDATE users
            SET balance_cents=balance_cents-?
            WHERE user_id=?
            ''',
            (stake, uid)
        )

        await con.execute(
            '''
            INSERT INTO ledger(
                user_id,
                amount_cents,
                reason
            )
            VALUES(?,?,?)
            ''',
            (
                uid,
                -stake,
                'Игра «Мины» — ставка'
            )
        )

        await con.execute(
            '''
            INSERT INTO game_sessions
            (
                id,
                user_id,
                stake,
                mines,
                mine_cells,
                revealed,
                status,
                created_at
            )
            VALUES(?,?,?,?,?,?,?,?)
            ''',
            (
                sid,
                uid,
                stake,
                mines,
                json.dumps(cells),
                '[]',
                'active',
                time.time()
            )
        )

        await con.commit()

    return {
        'session_id': sid,
        'stake': stake,
        'mines': mines,
        'revealed': [],
        'multiplier': 1.0,
        'balance_cents': row[0] - stake
    }


@app.post('/api/mines/reveal')
async def mines_reveal(
    payload: dict,
    user=Depends(authorized_user)
):
    uid = int(user['id'])

    sid = str(payload.get('session_id', ''))
    cell = int(payload.get('cell', -1))

    if cell < 0 or cell > 24:
        raise HTTPException(
            400,
            'Неверная клетка'
        )

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('BEGIN IMMEDIATE')

        cur = await con.execute(
            '''
            SELECT
                stake,
                mines,
                mine_cells,
                revealed,
                status
            FROM game_sessions
            WHERE id=? AND user_id=?
            ''',
            (sid, uid)
        )

        row = await cur.fetchone()

        if not row or row[4] != 'active':
            await con.rollback()

            raise HTTPException(
                404,
                'Активная игра не найдена'
            )

        stake, mines, mine_json, rev_json, _ = row

        mine_cells = json.loads(mine_json)
        revealed = json.loads(rev_json)

        if cell in revealed:
            await con.rollback()

            raise HTTPException(
                400,
                'Эта клетка уже открыта'
            )

        if cell in mine_cells:

            await con.execute(
                '''
                UPDATE game_sessions
                SET status='lost'
                WHERE id=?
                ''',
                (sid,)
            )

            await con.execute(
                '''
                INSERT INTO game_actions(
                    user_id,
                    game,
                    amount,
                    detail
                )
                VALUES(?,?,?,?)
                ''',
                (
                    uid,
                    'mines',
                    -stake,
                    json.dumps({
                        'result': 'mine',
                        'cell': cell
                    })
                )
            )

            await con.commit()

            return {
                'mine': True,
                'status': 'lost',
                'revealed': revealed + [cell],
                'mine_cells': mine_cells,
                'multiplier': 0,
                'payout_cents': 0
            }

        revealed.append(cell)

        await con.execute(
            '''
            UPDATE game_sessions
            SET revealed=?
            WHERE id=?
            ''',
            (
                json.dumps(revealed),
                sid
            )
        )

        await con.commit()

    safe_total = 25 - mines

    mult = 1.0

    for k in range(1, len(revealed) + 1):

        mult *= (
            (25 - (k - 1)) /
            (safe_total - (k - 1))
        ) * 0.97

    return {
        'mine': False,
        'status': 'active',
        'revealed': revealed,
        'multiplier': round(mult, 3),
        'payout_cents': int(stake * mult)
    }


@app.post('/api/mines/cashout')
async def mines_cashout(
    payload: dict,
    user=Depends(authorized_user)
):
    uid = int(user['id'])

    sid = str(payload.get('session_id', ''))

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('BEGIN IMMEDIATE')

        cur = await con.execute(
            '''
            SELECT
                stake,
                mines,
                revealed,
                status
            FROM game_sessions
            WHERE id=? AND user_id=?
            ''',
            (sid, uid)
        )

        row = await cur.fetchone()

        if not row or row[3] != 'active':
            await con.rollback()

            raise HTTPException(
                404,
                'Активная игра не найдена'
            )

        stake, mines, rev_json, _ = row

        count = len(
            json.loads(rev_json)
        )

        if count < 1:
            await con.rollback()

            raise HTTPException(
                400,
                'Открой хотя бы одну безопасную клетку'
            )

        mult = 1.0

        for k in range(1, count + 1):

            mult *= (
                (25 - (k - 1)) /
                (25 - mines - (k - 1))
            ) * 0.97

        payout = int(stake * mult)

        await con.execute(
            '''
            UPDATE game_sessions
            SET status='cashed_out'
            WHERE id=?
            ''',
            (sid,)
        )

        await con.execute(
            '''
            UPDATE users
            SET
                balance_cents=balance_cents+?,
                total_earned_cents=total_earned_cents+?
            WHERE user_id=?
            ''',
            (
                payout,
                payout,
                uid
            )
        )

        await con.execute(
            '''
            INSERT INTO ledger(
                user_id,
                amount_cents,
                reason
            )
            VALUES(?,?,?)
            ''',
            (
                uid,
                payout,
                'Выигрыш в «Мины»'
            )
        )

        await con.execute(
            '''
            INSERT INTO game_actions(
                user_id,
                game,
                amount,
                detail
            )
            VALUES(?,?,?,?)
            ''',
            (
                uid,
                'mines',
                payout,
                json.dumps({
                    'result': 'cashout',
                    'multiplier': round(mult, 3),
                    'opened': count
                })
            )
        )

        await con.commit()

    return {
        'ok': True,
        'payout_cents': payout,
        'multiplier': round(mult, 3)
    }


# =========================================================
# STEAM TRADE URL
# =========================================================

class TradeLink(BaseModel):
    url: str


@app.post('/api/trade-url')
async def save_trade_url(
    payload: TradeLink,
    user=Depends(authorized_user)
):
    url = payload.url.strip()

    if url and (
        len(url) > 500
        or not re.fullmatch(
            r'https://steamcommunity\.com/tradeoffer/new/'
            r'\?partner=\d+&token=[A-Za-z0-9_-]+',
            url
        )
    ):
        raise HTTPException(
            400,
            'Вставь корректную Steam Trade URL'
        )

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute(
            '''
            INSERT INTO user_settings(
                user_id,
                steam_trade_url
            )
            VALUES(?,?)

            ON CONFLICT(user_id)
            DO UPDATE SET
                steam_trade_url=excluded.steam_trade_url
            ''',
            (
                int(user['id']),
                url
            )
        )

        await con.commit()

    return {
        'ok': True,
        'url': url
    }


# =========================================================
# SELL INVENTORY ITEM
# =========================================================
@app.post('/api/inventory/sell')
async def sell_inventory_item(payload: dict, user=Depends(authorized_user)):
    uid = int(user['id'])
    item_id = int(payload.get('item_id', 0))
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('BEGIN IMMEDIATE')
        cur = await con.execute('''
            SELECT item_name, value_cents FROM user_inventory
            WHERE id=? AND user_id=? AND status='available'
        ''', (item_id, uid))
        item = await cur.fetchone()
        if not item:
            await con.rollback()
            raise HTTPException(404, 'Предмет недоступен для продажи')
        name, value = item
        await con.execute("UPDATE user_inventory SET status='sold' WHERE id=? AND user_id=?", (item_id, uid))
        await con.execute('UPDATE users SET balance_cents=balance_cents+?, total_earned_cents=total_earned_cents+? WHERE user_id=?', (value, value, uid))
        await con.execute('INSERT INTO ledger(user_id,amount_cents,reason) VALUES(?,?,?)', (uid, value, f'Продажа предмета: {name}'))
        await con.execute('INSERT INTO game_actions(user_id,game,amount,detail) VALUES(?,?,?,?)', (uid, 'sell', value, json.dumps({'item_id':item_id,'item':name}, ensure_ascii=False)))
        await con.commit()
    return {'ok': True, 'sold_cents': value, 'message': f'Предмет продан за {value/100:.2f} ⭐'}


# =========================================================
# WITHDRAW
# =========================================================

@app.post('/api/withdraw')
async def withdraw(
    payload: dict,
    user=Depends(authorized_user)
):
    uid = int(user['id'])

    item_id = int(
        payload.get('item_id', 0)
    )

    async with aiosqlite.connect(DB_PATH) as con:

        await con.execute('BEGIN IMMEDIATE')

        cur = await con.execute(
            '''
            SELECT steam_trade_url
            FROM user_settings
            WHERE user_id=?
            ''',
            (uid,)
        )

        s = await cur.fetchone()

        if not s or not s[0]:
            await con.rollback()

            raise HTTPException(
                400,
                'Сначала сохрани Steam Trade URL в инвентаре'
            )

        cur = await con.execute(
            '''
            SELECT item_name,status
            FROM user_inventory
            WHERE id=? AND user_id=?
            ''',
            (
                item_id,
                uid
            )
        )

        it = await cur.fetchone()

        if not it or it[1] != 'available':
            await con.rollback()

            raise HTTPException(
                404,
                'Предмет недоступен для вывода'
            )

        cur = await con.execute('SELECT value_cents FROM user_inventory WHERE id=? AND user_id=?', (item_id, uid))
        value_row = await cur.fetchone()
        if not value_row or int(value_row[0] or 0) < 10000:
            await con.rollback()
            raise HTTPException(400, 'Минимальная стоимость предмета для вывода — 100 ⭐')

        await con.execute(
            '''
            UPDATE user_inventory
            SET status='withdraw_requested'
            WHERE id=?
            ''',
            (item_id,)
        )

        await con.execute(
            '''
            INSERT INTO game_actions(
                user_id,
                game,
                amount,
                detail
            )
            VALUES(?,?,?,?)
            ''',
            (
                uid,
                'withdraw',
                0,
                json.dumps(
                    {
                        'item_id': item_id,
                        'item': it[0]
                    },
                    ensure_ascii=False
                )
            )
        )

        await con.commit()

    return {
        'ok': True,
        'message': (
            'Заявка на вывод создана. '
            'Передача предмета подтверждается администратором.'
        )
    }

# =========================================================
# PROMO CASE
# =========================================================

@app.post('/api/promo/redeem')
async def redeem_promo(payload: dict, user=Depends(authorized_user)):
    uid = int(user['id'])
    code = str(payload.get('code', '')).strip().upper()
    if not code:
        raise HTTPException(400, 'Введи промокод')

    case = next(c for c in CASES if c['id'] == 'promo')
    drop = pick_item(case)
    hash_name = market_hash_name(drop['name'], drop['kind'])
    market = await get_steam_market_data(hash_name)
    image = market.get('image_url', '') if market else ''
    value = int(market.get('price_cents') or drop['value']) if market else drop['value']
    price_source = market.get('source', 'steam') if market and market.get('success') else 'estimate'

    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('BEGIN IMMEDIATE')
        cur = await con.execute('SELECT id,max_uses,used_count,active FROM promo_codes WHERE code=?', (code,))
        promo = await cur.fetchone()
        if not promo:
            await con.rollback()
            raise HTTPException(404, 'Промокод не найден')
        promo_id, max_uses, used_count, active = promo
        if not active or used_count >= max_uses:
            await con.rollback()
            raise HTTPException(400, 'Промокод больше недоступен')
        cur = await con.execute('SELECT 1 FROM promo_redemptions WHERE promo_id=? AND user_id=?', (promo_id, uid))
        if await cur.fetchone():
            await con.rollback()
            raise HTTPException(400, 'Ты уже активировал этот промокод')

        cur = await con.execute("""
            INSERT INTO user_inventory(user_id,item_name,item_image,value_cents,status,source)
            VALUES(?,?,?,?,?,?)
        """, (uid, hash_name, image, value, 'available', f'promo:{code}:{price_source}'))
        item_id = cur.lastrowid
        await con.execute('INSERT INTO promo_redemptions(promo_id,user_id) VALUES(?,?)', (promo_id, uid))
        new_used = used_count + 1
        await con.execute('UPDATE promo_codes SET used_count=?, active=? WHERE id=?', (new_used, 0 if new_used >= max_uses else 1, promo_id))
        await con.execute("""
            INSERT INTO drop_feed(user_id,display_name,item_name,item_value,item_image)
            VALUES(?,?,?,?,?)
        """, (uid, user.get('first_name','Игрок'), drop['name'], value, image))
        await con.execute("""
            INSERT INTO game_actions(user_id,game,amount,detail) VALUES(?,?,?,?)
        """, (uid, 'promo_case', 0, json.dumps({'code': code, 'item': drop['name'], 'value': value}, ensure_ascii=False)))
        await con.commit()

    return {'ok': True, 'item': {'id': item_id, 'name': drop['name'], 'value_cents': value, 'image_url': image}, 'promo_code': code}


@app.get('/api/admin/promo-codes')
async def admin_promo_codes(user=Depends(authorized_user)):
    require_admin(user)
    async with aiosqlite.connect(DB_PATH) as con:
        cur = await con.execute('SELECT id,code,max_uses,used_count,active,created_at FROM promo_codes ORDER BY id DESC')
        rows = await cur.fetchall()
    return {'promo_codes': [dict(id=r[0], code=r[1], max_uses=r[2], used_count=r[3], active=bool(r[4]), created_at=r[5]) for r in rows]}


@app.post('/api/admin/promo-codes')
async def admin_create_promo(payload: dict, user=Depends(authorized_user)):
    require_admin(user)
    code = re.sub(r'[^A-Z0-9_-]', '', str(payload.get('code','')).upper())[:32]
    max_uses = int(payload.get('max_uses', 0))
    if len(code) < 3:
        raise HTTPException(400, 'Промокод должен содержать минимум 3 символа')
    if max_uses < 1 or max_uses > 1000000:
        raise HTTPException(400, 'Количество активаций должно быть от 1 до 1 000 000')
    async with aiosqlite.connect(DB_PATH) as con:
        try:
            await con.execute('INSERT INTO promo_codes(code,max_uses) VALUES(?,?)', (code, max_uses))
            await con.commit()
        except aiosqlite.IntegrityError:
            raise HTTPException(400, 'Такой промокод уже существует')
    return {'ok': True, 'code': code, 'max_uses': max_uses}


@app.delete('/api/admin/promo-codes/{promo_id}')
async def admin_delete_promo(promo_id: int, user=Depends(authorized_user)):
    require_admin(user)
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('UPDATE promo_codes SET active=0 WHERE id=?', (promo_id,))
        await con.commit()
    return {'ok': True}


# =========================================================
# TASKS, REFERRAL RACE AND ADMIN
# =========================================================
ADMIN_ID = 1001346082


def require_admin(user):
    if int(user.get('id', 0)) != ADMIN_ID:
        raise HTTPException(403, 'Доступ только для администратора')


async def ensure_task_schema(con):
    """Idempotent task schema repair for deployments that missed startup migrations."""
    await con.execute("""CREATE TABLE IF NOT EXISTS app_tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL DEFAULT '',
        reward_cents INTEGER NOT NULL DEFAULT 0,
        active INTEGER NOT NULL DEFAULT 1
    )""")
    cur = await con.execute('PRAGMA table_info(app_tasks)')
    cols = {row[1] for row in await cur.fetchall()}
    if 'task_type' not in cols:
        await con.execute("ALTER TABLE app_tasks ADD COLUMN task_type TEXT NOT NULL DEFAULT 'manual'")
    if 'channel_username' not in cols:
        await con.execute("ALTER TABLE app_tasks ADD COLUMN channel_username TEXT NOT NULL DEFAULT ''")
    await con.execute("""CREATE TABLE IF NOT EXISTS task_claims (
        user_id INTEGER NOT NULL, task_id INTEGER NOT NULL,
        claimed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        PRIMARY KEY(user_id, task_id)
    )""")
    cur = await con.execute('PRAGMA table_info(task_claims)')
    claim_cols = {row[1] for row in await cur.fetchall()}
    if 'user_id' not in claim_cols:
        await con.execute('ALTER TABLE task_claims ADD COLUMN user_id INTEGER NOT NULL DEFAULT 0')
    if 'task_id' not in claim_cols:
        await con.execute('ALTER TABLE task_claims ADD COLUMN task_id INTEGER NOT NULL DEFAULT 0')
    if 'claimed_at' not in claim_cols:
        await con.execute("ALTER TABLE task_claims ADD COLUMN claimed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP")
    await con.commit()


async def verify_task_subscription(task, telegram_user_id):
    channel = str(task[5] or '').strip()
    if not channel:
        raise HTTPException(400, 'У задания не указан Telegram-канал')
    if not BOT_TOKEN:
        raise HTTPException(503, 'Проверка подписки недоступна: не настроен BOT_TOKEN')
    if not channel.startswith('@'):
        channel = '@' + channel.lstrip('@')
    url = f'https://api.telegram.org/bot{BOT_TOKEN}/getChatMember'
    try:
        timeout = aiohttp.ClientTimeout(total=12)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params={'chat_id': channel, 'user_id': int(telegram_user_id)}) as resp:
                data = await resp.json(content_type=None)
        if not data.get('ok'):
            raise HTTPException(400, 'Не удалось проверить канал. Добавь бота администратором канала и проверь @username.')
        member = data.get('result') or {}
        status = member.get('status')
        if status in ('creator', 'administrator', 'member') or (status == 'restricted' and member.get('is_member')):
            return True
        return False
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(502, 'Telegram временно не ответил. Попробуй ещё раз.')


@app.get('/api/tasks')
async def get_tasks(user=Depends(authorized_user)):
    uid = int(user['id'])
    try:
        async with aiosqlite.connect(DB_PATH) as con:
            await ensure_task_schema(con)
            cur = await con.execute('''
                SELECT id,title,description,reward_cents,
                       COALESCE(task_type,'manual'),COALESCE(channel_username,'')
                FROM app_tasks WHERE active=1 ORDER BY id DESC
            ''')
            rows = await cur.fetchall()
            cur = await con.execute('SELECT task_id FROM task_claims WHERE user_id=?', (uid,))
            claimed = {int(row[0]) for row in await cur.fetchall()}
        return {'tasks': [{
            'id': int(r[0]), 'title': r[1], 'description': r[2],
            'reward_cents': int(r[3] or 0), 'task_type': r[4],
            'channel_username': r[5], 'completed': int(r[0]) in claimed
        } for r in rows]}
    except Exception as exc:
        print(f'[JAKONI] GET /api/tasks failed: {type(exc).__name__}: {exc}')
        raise HTTPException(500, 'Не удалось загрузить задания. Проверь схему app_tasks/task_claims в SQLite.')


@app.post('/api/tasks/{task_id}/claim')
async def claim_task(task_id:int,user=Depends(authorized_user)):
    uid=int(user['id'])
    async with aiosqlite.connect(DB_PATH) as con:
        await ensure_task_schema(con)
        cur=await con.execute('SELECT id,title,description,reward_cents,task_type,channel_username FROM app_tasks WHERE id=? AND active=1',(task_id,))
        task=await cur.fetchone()
        if not task:
            raise HTTPException(404,'Задание не найдено')
        if task[4] == 'telegram_subscription':
            if not await verify_task_subscription(task, uid):
                raise HTTPException(403, 'Подписка не найдена. Подпишись на канал и нажми «Проверить подписку» ещё раз.')
        await con.execute('BEGIN IMMEDIATE')
        try:
            await con.execute('INSERT INTO task_claims(user_id,task_id) VALUES(?,?)',(uid,task_id))
        except Exception:
            await con.rollback()
            raise HTTPException(409,'Задание уже выполнено')
        reward=int(task[3])
        await con.execute('UPDATE users SET balance_cents=balance_cents+?, total_earned_cents=total_earned_cents+? WHERE user_id=?',(reward,reward,uid))
        await con.execute('INSERT INTO ledger(user_id,amount_cents,reason) VALUES(?,?,?)',(uid,reward,'Награда за задание'))
        await con.commit()
    return {'ok':True,'reward_cents':reward}


@app.get('/api/race')
async def referral_race(user=Depends(authorized_user)):
    async with aiosqlite.connect(DB_PATH) as con:
        cur=await con.execute("""SELECT u.user_id, COUNT(r.user_id) AS refs
            FROM users u LEFT JOIN users r ON r.referrer_id=u.user_id AND r.is_active=1
            WHERE u.is_active=1 GROUP BY u.user_id ORDER BY refs DESC,u.user_id ASC LIMIT 10""")
        rows=await cur.fetchall()
        cur=await con.execute('SELECT place,reward_cents FROM race_prizes ORDER BY place LIMIT 10')
        prizes=await cur.fetchall()
    prize_map = {int(place): int(value) for place, value in prizes}
    leaderboard = [{
        'place': index + 1,
        'name': f'Игрок {str(row[0])[-4:]}',
        'referrals': int(row[1]),
        'prize_cents': prize_map.get(index + 1, 0)
    } for index, row in enumerate(rows)]
    return {
        'leaderboard': leaderboard,
        'prizes': [{'place': p, 'reward_cents': v} for p, v in prizes]
    }


@app.get('/api/admin/tasks')
async def admin_tasks(user=Depends(authorized_user)):
    require_admin(user)
    async with aiosqlite.connect(DB_PATH) as con:
        await ensure_task_schema(con)
        cur=await con.execute('SELECT id,title,description,reward_cents,active,task_type,channel_username FROM app_tasks ORDER BY id DESC')
        rows=await cur.fetchall()
    return {'tasks':[{'id':r[0],'title':r[1],'description':r[2],'reward_cents':r[3],'active':bool(r[4]),'task_type':r[5],'channel_username':r[6]} for r in rows]}


@app.post('/api/admin/tasks')
async def admin_create_task(payload:dict,user=Depends(authorized_user)):
    require_admin(user)
    title=str(payload.get('title','')).strip()[:120]
    description=str(payload.get('description','')).strip()[:500]
    reward=int(payload.get('reward_cents',0))
    task_type=str(payload.get('task_type','manual'))
    channel=str(payload.get('channel_username','')).strip().lstrip('@')
    if task_type not in ('manual','telegram_subscription'):
        raise HTTPException(400,'Неизвестный тип задания')
    if task_type == 'telegram_subscription' and not channel:
        raise HTTPException(400,'Для проверки подписки укажи username канала')
    if not title or reward<1 or reward>100000000:
        raise HTTPException(400,'Укажи название и корректную награду')
    async with aiosqlite.connect(DB_PATH) as con:
        await ensure_task_schema(con)
        cur=await con.execute('INSERT INTO app_tasks(title,description,reward_cents,active,task_type,channel_username) VALUES(?,?,?,1,?,?)',(title,description,reward,task_type,channel))
        await con.commit()
        return {'ok':True,'id':cur.lastrowid}


@app.patch('/api/admin/tasks/{task_id}')
async def admin_update_task(task_id:int,payload:dict,user=Depends(authorized_user)):
    require_admin(user)
    active=1 if payload.get('active',True) else 0
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('UPDATE app_tasks SET active=? WHERE id=?',(active,task_id)); await con.commit()
    return {'ok':True}


@app.delete('/api/admin/tasks/{task_id}')
async def admin_delete_task(task_id: int, user=Depends(authorized_user)):
    require_admin(user)
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('DELETE FROM task_claims WHERE task_id=?', (task_id,))
        await con.execute('DELETE FROM app_tasks WHERE id=?', (task_id,))
        await con.commit()
    return {'ok': True}


@app.put('/api/admin/race-prizes')
async def admin_race_prizes(payload:dict,user=Depends(authorized_user)):
    require_admin(user)
    prizes=payload.get('prizes',[])
    if len(prizes) != 10:
        raise HTTPException(400,'Нужно передать призы для всех 10 мест')
    async with aiosqlite.connect(DB_PATH) as con:
        await con.execute('BEGIN IMMEDIATE')
        for row in prizes:
            place=int(row.get('place',0)); reward=int(row.get('reward_cents',0))
            if not 1<=place<=10 or reward<0 or reward>100000000:
                await con.rollback()
                raise HTTPException(400,'Некорректный приз')
            await con.execute('INSERT INTO race_prizes(place,reward_cents) VALUES(?,?) ON CONFLICT(place) DO UPDATE SET reward_cents=excluded.reward_cents',(place,reward))
        await con.commit()
    return {'ok':True}
