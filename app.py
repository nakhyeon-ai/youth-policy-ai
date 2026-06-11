import streamlit as st

st.set_page_config(
    page_title="YouthPolicy AI",
    page_icon="🧭",
    layout="centered"
)

st.title("🧭 YouthPolicy AI")
st.subheader("AI 기반 청년정책 맞춤 추천 서비스")

st.write("""
청년들은 주거, 취업, 교육, 생활비 등 다양한 지원정책이 있어도
자신에게 어떤 정책이 필요한지 찾기 어려운 경우가 많습니다.

YouthPolicy AI는 사용자의 나이, 지역, 현재 상태, 소득 수준, 관심 분야를 바탕으로
필요한 청년정책 분야를 추천하고, 실제로 확인할 수 있는 공식 사이트까지 안내합니다.
""")

st.divider()

st.header("📌 사용자 정보 입력")

age = st.slider("나이", 15, 39, 22)

region = st.selectbox(
    "거주 지역",
    [
        "서울", "경기", "인천", "부산", "대구", "광주", "대전", "울산", "세종",
        "강원", "충북", "충남", "전북", "전남", "경북", "경남", "제주"
    ]
)

status = st.selectbox(
    "현재 상태",
    ["대학생", "취업준비생", "직장인", "무직", "자영업 준비", "기타"]
)

income = st.selectbox(
    "월 소득 수준",
    ["없음", "100만원 미만", "100~200만원", "200~300만원", "300만원 이상"]
)

interest = st.selectbox(
    "가장 관심 있는 분야",
    ["주거", "취업", "교육", "금융·복지", "문화·생활"]
)

need = st.selectbox(
    "현재 가장 필요한 도움",
    [
        "월세/주거비 부담",
        "일자리 찾기",
        "자격증/교육비",
        "생활비 부담",
        "문화생활 비용",
        "진로 고민"
    ]
)

st.divider()

if st.button("AI 정책 추천받기"):

    score = 0
    reasons = []
    recommendations = []
    check_list = []
    policy_cards = []

    # 기본 조건 분석
    if 19 <= age <= 34:
        score += 20
        reasons.append("청년정책의 주요 대상 연령대에 해당합니다.")
    else:
        reasons.append("일부 청년정책은 연령 조건이 다를 수 있으므로 신청 전 확인이 필요합니다.")

    if status in ["대학생", "취업준비생", "무직"]:
        score += 20
        reasons.append("학업, 취업, 생활 안정 관련 지원정책을 확인할 필요가 있습니다.")

    if income in ["없음", "100만원 미만", "100~200만원"]:
        score += 20
        reasons.append("소득 수준을 고려할 때 경제적 지원정책 탐색이 필요합니다.")

    # 주거 분야
    if interest == "주거" or need == "월세/주거비 부담":
        score += 20
        recommendations.append("🏠 주거 지원 정책")
        recommendations.append("예: 청년 월세 지원, 전월세 보증금 지원, 주거 상담 서비스")

        check_list += [
            "거주 지역",
            "소득 기준",
            "임대차 계약 여부",
            "무주택 여부",
            "신청 기간",
            "제출 서류"
        ]

        policy_cards.append({
            "title": "청년 월세·주거비 지원",
            "desc": "월세나 주거비 부담이 큰 청년이 우선적으로 확인해볼 만한 정책 분야입니다.",
            "keyword": "청년 월세 지원, 청년 주거비 지원, 전월세 보증금 지원",
            "site": "온통청년 정책검색",
            "url": "https://www.youthcenter.go.kr/youthPolicy/ythPlcyTotalSearch"
        })

        if region == "서울":
            policy_cards.append({
                "title": "서울 청년 주거 지원",
                "desc": "서울 거주자는 서울시 청년 주거 지원 정책을 따로 확인하는 것이 좋습니다.",
                "keyword": "서울 청년 월세 지원, 서울 청년 주거 지원",
                "site": "청년몽땅정보통",
                "url": "https://youth.seoul.go.kr/"
            })

    # 취업 분야
    if interest == "취업" or need == "일자리 찾기":
        score += 20
        recommendations.append("💼 취업 지원 정책")
        recommendations.append("예: 취업 상담, 직무 교육, 면접 지원, 일자리 매칭 프로그램")

        check_list += [
            "구직 상태",
            "졸업 여부",
            "참여 가능한 교육 기간",
            "지역별 모집 여부",
            "중복 참여 가능 여부"
        ]

        policy_cards.append({
            "title": "청년 취업지원·일자리 매칭",
            "desc": "취업준비생이나 무직 상태라면 구직 상담, 직무교육, 일자리 매칭 정책을 확인해볼 수 있습니다.",
            "keyword": "청년 취업지원, 국민취업지원제도, 청년도전지원사업, 직무교육",
            "site": "고용24",
            "url": "https://www.work24.go.kr/"
        })

    # 교육 분야
    if interest == "교육" or need == "자격증/교육비":
        score += 15
        recommendations.append("📚 교육·역량 강화 정책")
        recommendations.append("예: 자격증 응시료 지원, 직업훈련, 온라인 교육 지원")

        check_list += [
            "교육 분야",
            "지원 가능한 자격증 종류",
            "수강 기간",
            "본인 부담금 여부",
            "수료 조건"
        ]

        policy_cards.append({
            "title": "자격증·직업훈련 지원",
            "desc": "자격증 준비나 직무역량 강화를 위한 교육비 지원 정책을 확인해볼 수 있습니다.",
            "keyword": "자격증 응시료 지원, 직업훈련, 국민내일배움카드, 청년 교육비 지원",
            "site": "고용24",
            "url": "https://www.work24.go.kr/"
        })

    # 금융 복지 분야
    if interest == "금융·복지" or need == "생활비 부담":
        score += 15
        recommendations.append("💰 금융·복지 지원 정책")
        recommendations.append("예: 청년 자산형성 지원, 생활비 지원, 금융 상담")

        check_list += [
            "소득 기준",
            "재산 기준",
            "중복 지원 가능 여부",
            "근로 여부",
            "제출 서류"
        ]

        policy_cards.append({
            "title": "청년 자산형성·생활비 지원",
            "desc": "소득이 낮거나 생활비 부담이 큰 경우, 자산형성·복지 지원 정책을 확인해볼 수 있습니다.",
            "keyword": "청년 자산형성, 청년 생활비 지원, 청년 금융복지, 청년 저축",
            "site": "온통청년 정책검색",
            "url": "https://www.youthcenter.go.kr/youthPolicy/ythPlcyTotalSearch"
        })

    # 문화 생활 분야
    if interest == "문화·생활" or need == "문화생활 비용":
        score += 10
        recommendations.append("🎟️ 문화·생활 지원 정책")
        recommendations.append("예: 문화비 지원, 교통비 지원, 청년 커뮤니티 프로그램")

        check_list += [
            "거주 지역",
            "연령 조건",
            "사용 가능 기간",
            "지원 금액",
            "사용처 제한"
        ]

        policy_cards.append({
            "title": "문화비·교통비·생활지원",
            "desc": "문화생활, 교통비, 청년 커뮤니티 관련 생활지원 정책을 확인해볼 수 있습니다.",
            "keyword": "청년 문화비 지원, 청년 교통비 지원, 청년 생활지원",
            "site": "온통청년 정책검색",
            "url": "https://www.youthcenter.go.kr/youthPolicy/ythPlcyTotalSearch"
        })

    # 진로 고민
    if need == "진로 고민":
        score += 10
        recommendations.append("🧩 진로 상담 및 멘토링 정책")
        recommendations.append("예: 진로 상담, 멘토링, 청년센터 상담 프로그램")

        check_list += [
            "상담 가능 지역",
            "신청 방식",
            "상담 분야",
            "온라인/오프라인 여부"
        ]

        policy_cards.append({
            "title": "진로 상담·멘토링",
            "desc": "진로 방향을 정하기 어렵다면 청년센터 상담이나 멘토링 프로그램을 확인해볼 수 있습니다.",
            "keyword": "청년 진로상담, 청년 멘토링, 청년센터 상담",
            "site": "온통청년",
            "url": "https://www.youthcenter.go.kr/"
        })

    # 지역별 포털 추가
    if region == "서울":
        policy_cards.append({
            "title": "서울 청년정책 통합 확인",
            "desc": "서울 거주자는 서울시 청년정책을 따로 확인하는 것이 좋습니다.",
            "keyword": "서울 청년정책, 서울 청년 지원, 서울 청년 월세",
            "site": "청년몽땅정보통",
            "url": "https://youth.seoul.go.kr/"
        })

    if region == "경기":
        policy_cards.append({
            "title": "경기도 청년정책 통합 확인",
            "desc": "경기도 거주자는 경기청년포털에서 지역 맞춤 정책을 확인할 수 있습니다.",
            "keyword": "경기도 청년정책, 청년기본소득, 청년면접수당",
            "site": "경기청년포털",
            "url": "https://youth.gg.go.kr/"
        })

    if region == "인천":
        policy_cards.append({
            "title": "인천 청년정책 통합 확인",
            "desc": "인천 거주자는 인천청년포털에서 지역 청년 지원사업을 확인할 수 있습니다.",
            "keyword": "인천 청년정책, 인천 청년 지원",
            "site": "인천청년포털",
            "url": "https://youth.incheon.go.kr/"
        })

    if score > 100:
        score = 100

    # 결과 출력
    st.header("📊 분석 결과")

    st.metric("정책 추천 필요도", f"{score}%")
    st.progress(score / 100)

    if score < 40:
        st.success("현재는 특정 정책보다 기본적인 청년정책 정보 탐색이 적합합니다.")
    elif score < 70:
        st.warning("관심 분야에 맞는 청년정책을 찾아볼 필요가 있습니다.")
    else:
        st.error("현재 상황에 맞는 청년정책을 적극적으로 확인해보는 것이 좋습니다.")

    st.subheader("🔍 추천 이유")
    for reason in reasons:
        st.write("- " + reason)

    st.subheader("✅ 추천 정책 분야")
    if recommendations:
        for rec in recommendations:
            st.write("- " + rec)
    else:
        st.write("- 입력한 조건에 따라 기본 청년정책 정보를 먼저 확인해보세요.")

    st.subheader("📋 신청 전 확인할 조건")
    if check_list:
        unique_checks = list(dict.fromkeys(check_list))
        for item in unique_checks:
            st.write("- " + item)
    else:
        st.write("- 나이, 거주 지역, 소득 기준, 신청 기간을 확인하세요.")

    st.divider()

    st.subheader("🎯 바로 확인해볼 만한 정책 후보")

    if policy_cards:
        for policy in policy_cards:
            st.markdown(f"### {policy['title']}")
            st.write(policy["desc"])
            st.write(f"**추천 검색어:** {policy['keyword']}")
            st.markdown(f"👉 [{policy['site']} 바로가기]({policy['url']})")
            st.markdown("---")
    else:
        st.write("입력한 조건에 따라 온통청년에서 청년정책을 검색해보세요.")
        st.markdown("👉 [온통청년 정책검색 바로가기](https://www.youthcenter.go.kr/youthPolicy/ythPlcyTotalSearch)")

    st.subheader("🔗 공식 청년정책 사이트 모음")

    st.markdown("- [온통청년 전국 청년정책 통합검색](https://www.youthcenter.go.kr/youthPolicy/ythPlcyTotalSearch)")
    st.markdown("- [청년몽땅정보통 - 서울 청년정책](https://youth.seoul.go.kr/)")
    st.markdown("- [경기청년포털 - 경기도 청년정책](https://youth.gg.go.kr/)")
    st.markdown("- [인천청년포털 - 인천 청년정책](https://youth.incheon.go.kr/)")
    st.markdown("- [고용24 - 취업·훈련·구직 지원](https://www.work24.go.kr/)")

    st.info("""
    이 서비스는 실제 정책 신청 가능 여부를 확정하는 것이 아니라,
    사용자의 상황에 맞는 정책 분야를 추천하는 참고용 서비스입니다.
    실제 신청 조건, 신청 기간, 제출 서류는 공식 청년정책 사이트나 지자체 홈페이지에서 반드시 다시 확인해야 합니다.
    """)