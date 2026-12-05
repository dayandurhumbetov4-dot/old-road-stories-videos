"""infocards.html üçün URL: from infocard_url import card; card({'k':'compare',...}) -> 'infocards.html?d=...'"""
import json,base64
def card(d): return 'infocards.html?d='+base64.urlsafe_b64encode(json.dumps(d,ensure_ascii=False).encode()).decode()
