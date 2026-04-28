def check_patterns(room_name, new_shoe):
    '''
    들어온 데이터(shoe)의 패턴을 분석해 우리가 원하는 배열이면 알림 문구를 리턴합니다.
    (예시: 'B'가 4번 연속 나왔을 때, 혹은 'P'가 4번 연속 등)
    '''
    # 데이터가 4개 이하일 경우 패턴 분석 패스
    if len(new_shoe) < 4:
        return None
        
    last_four = new_shoe[-4:]
    
    # 뱅커 4번 연속 (장줄)
    if last_four == 'BBBB':
        return f"🔥 **{room_name}** | 뱅커(Ba) 4번 연속 줄 탑승 주의!"
        
    # 플레이어 4번 연속
    elif last_four == 'PPPP':
        return f"🧊 **{room_name}** | 플레이어(Pl) 4번 연속 줄 탑승 주의!"
        
    # 데칼코마니 (퐁당퐁당)
    elif last_four == 'BPBP' or last_four == 'PBPB':
        return f"🔄 **{room_name}** | 퐁당퐁당 4연속 발생 중!"
        
    # 타이가 끼어있는 경우 위험 알림 (예: 타이 연속)
    elif 'TT' in last_four:
        return f"⚠️ **{room_name}** | 타이(Tie) 연속 출몰 구간. 관망 권장!"

    return None
