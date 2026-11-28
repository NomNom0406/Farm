import os

# import validators.volgactf

CONFIG = {
    'DEBUG': os.getenv('DEBUG') == '1',

    # ============================================================
    # TEAMS — điền IP các team BTC cho vào đây
    # ============================================================
    # 'TEAMS': {
    #     f'Team #{i}': f'10.60.{i}.3'
    #     for i in range(0, 10)
    # },
    'TEAMS': {
        'Team 1': '10.60.1.3',
        'Team 2': '10.60.2.3',
        # 'Team 3': '10.60.3.3',
    },

    # ============================================================
    # FLAG FORMAT — điền regex BTC cho vào đây
    # ============================================================
    # 'FLAG_FORMAT': r'[A-Z0-9]{31}=',
    # 'FLAG_FORMAT': r'CTF\.Moscow\{[a-zA-Z\.0-9_-]+\}',
    'FLAG_FORMAT': r'FHACKER2026\{[A-Za-z0-9_\-]+\}',

    # ============================================================
    # SUBMIT ENDPOINT — BTC cho dạng nào thì bỏ comment dạng đó
    # ============================================================

    # --- DẠNG TCP (BTC cho host + port) ---
    # 'SYSTEM_PROTOCOL': 'forcad_tcp',
    # 'SYSTEM_HOST': '10.10.10.10', # thay bằng IP/host BTC cho 
    # 'SYSTEM_PORT': '31337', # thay bằng port BTC cho  
    # 'TEAM_TOKEN': 'token-BTC-cho', # nếu có token, nếu không thì bỏ dòng này

    # --- DẠNG HTTP (BTC cho URL) ---
    # 'SYSTEM_PROTOCOL': 'ructf_http',
    # 'SYSTEM_URL': 'http://10.10.10.10/flags', # thay bằng URL BTC cho
    # 'SYSTEM_TOKEN': 'token-BTC-cho', # thay bằng token của team bạn

    # ============================================================
    # GIỚI HẠN SUBMIT — thường không cần đổi
    # ============================================================
    'SUBMIT_FLAG_LIMIT': 100,
    'SUBMIT_PERIOD': 2,
    'FLAG_LIFETIME': 5 * 60,

    # ============================================================
    # MẬT KHẨU WEB UI — đổi theo ý mày
    # ============================================================
    'SERVER_PASSWORD': os.getenv('SERVER_PASSWORD') or '1234',

    'TIMEZONE': 'Asia/Ho_Chi_Minh',
}