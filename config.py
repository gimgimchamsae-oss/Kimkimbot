# config.py
# 텔레그램 봇 토큰 및 챗 아이디 정보 (비워둔 채로 제공)
TELEGRAM_BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN_HERE"
CHAT_ID = "YOUR_CHAT_ID_HERE"

# API 통신에 필요한 기본 헤더 (n8n 차단 우회 및 위장 목적)
GAME_API_URL = "https://game.phocoa.com/webhook/api/3matrix4"
DEFAULT_HEADERS = {
    'Referer': 'https://game.phocoa.com/webhook/html/3matrix4',
    'Origin': 'https://game.phocoa.com',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*'
}

# 데이터를 얼마나 자주 갱신할지 (초 단위 타임아웃 딜레이)
POLLING_INTERVAL = 3.0
