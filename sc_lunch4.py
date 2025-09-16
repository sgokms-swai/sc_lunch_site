import streamlit as st
import requests
import datetime

st.set_page_config(layout="centered")  # 페이지 레이아웃을 중앙으로 설정

st.title('🍚 오늘의 성곡 급식 메뉴 🍚')

# 날짜 입력 위젯
selected_date = st.date_input(
    '날짜를 선택하세요',
    datetime.date.today(),
    help="메뉴를 확인할 날짜를 선택해주세요."
)

# 날짜를 'YYYYMMDD' 형식의 문자열로 변환
formatted_date = selected_date.strftime('%Y%m%d')

# API 호출
url = 'http://open.neis.go.kr/hub/mealServiceDietInfo?'
params = {
    'Type': 'json',
    'ATPT_OFCDC_SC_CODE': 'D10',  # 대구광역시교육청
    'SD_SCHUL_CODE': '7271032',    # 대구초등학교
    'MLSV_YMD': formatted_date
}

res = requests.get(url, params=params)
data = res.json()

# 구분선
st.divider()

# 급식 메뉴 표시
try:
    meal_info = data['mealServiceDietInfo'][1]['row'][0]['DDISH_NM']
    meal_list = meal_info.split('<br/>')

    st.subheader(f"{selected_date.strftime('%Y년 %m월 %d일')} 급식 메뉴 ✨")
    
    # 각 메뉴 앞에 아이콘을 붙여 보기 좋게 표시
    for dish in meal_list:
        st.write(f"▪️ {dish.strip()}")

except (KeyError, IndexError):
    st.warning('⚠️ 해당 날짜에는 급식이 없습니다.')
    st.info('다른 날짜를 선택하거나, 공휴일/주말인지 확인해주세요.')

