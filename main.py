import time
import requests
import sys

from config import GAME_API_URL, DEFAULT_HEADERS, POLLING_INTERVAL
from analyzer import check_patterns
from notifier import send_telegram_message

# 각 룸별 이전 Shoe 데이터를 캐싱해둘 딕셔너리
previous_shoes = {}

def fetch_data():
    """게임 서버 API(n8n)를 때려 최신 데이터를 추출합니다."""
    try:
        response = requests.post(GAME_API_URL, headers=DEFAULT_HEADERS, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"[데이터 수집 에러] 서버나 네트워크 문제 발생: {e}")
        return None

def main_loop():
    print("====================================")
    print(" Kimkimbot 실시간 바카라 탐지기 가동")
    print("====================================")
    
    while True:
        data = fetch_data()
        
        if data:
            for room in data:
                room_id = room.get('table_id')
                room_name = room.get('table_nm', f"알수없는 룸({room_id})")
                current_shoe = room.get('shoe', '')
                
                # 처음 보는 룸이라면 상태를 캐시하고 넘어간다
                if room_id not in previous_shoes:
                    previous_shoes[room_id] = current_shoe
                    continue
                
                old_shoe = previous_shoes[room_id]
                
                # 데이터 변동(새로운 결과가 나옴)이 있다면 분석 로직 실행
                if current_shoe != old_shoe:
                    # 새로 들어온 글자만 확인하는 등 정밀 조작 가능. 여기선 간단히 전체를 파싱
                    alert_msg = check_patterns(room_name, current_shoe)
                    
                    if alert_msg:
                        send_telegram_message(alert_msg)
                    
                    # 캐시 업데이트
                    previous_shoes[room_id] = current_shoe

        # 서버 부하 및 차단 방지를 위한 딜레이
        time.sleep(POLLING_INTERVAL)

if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("\n[!] 사용자에 의해 프로그램이 정지되었습니다.")
        sys.exit(0)
