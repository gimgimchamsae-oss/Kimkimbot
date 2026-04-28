import requests
from config import TELEGRAM_BOT_TOKEN, CHAT_ID

def send_telegram_message(message):
    '''텔레그램 API를 이용해 지정된 챗 아이디로 메시지 발송'''
    if TELEGRAM_BOT_TOKEN == "YOUR_TELEGRAM_BOT_TOKEN_HERE" or CHAT_ID == "YOUR_CHAT_ID_HERE":
        print("[!] 알림 발송 차단: 텔레그램 토큰 설정이 필요하거나 누락되었습니다.")
        # 윈도우 cp949 콘솔 에러 방지를 위해 특수문자 제거 출력
        safe_msg = message.encode('euc-kr', 'ignore').decode('euc-kr')
        print(f"[Console Message] {safe_msg}")
        return False
        
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': CHAT_ID,
        'text': message,
        'parse_mode': 'Markdown'
    }
    
    try:
        res = requests.post(url, json=payload)
        if res.status_code == 200:
            print(f"[알림발송] 성공적으로 메세지 전달됨: {message[:20]}...")
            return True
        else:
            print(f"[알림에러] 발송 실패. 코드: {res.status_code}")
            return False
    except Exception as e:
        print(f"[알림에러] 네트워크 발송 중 크래시: {str(e)}")
        return False
