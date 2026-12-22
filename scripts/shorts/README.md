# 쇼츠 '면접관 노트' 제작
순서: voice.py(대본 L 수정, supertonic 공개 음성 모델) → stt.py(받아쓰기 확인) → scene.py(화면) → audio.py(효과음·배경음 직접 합성) → render.py 0 / render.py 1 → ffmpeg로 합치기
- 글꼴: npm @fontsource/nanum-pen-script, pretendard → font/ 아래
- 음성 모델 이용 조건상 'AI로 만든 음성' 표시를 화면과 설명란에 넣는다
- 같은 화면 틀만 반복하면 수익 창출 제외 대상이 될 수 있으므로 회차마다 장면과 전개를 바꾼다
- 2·3화: voice2.py → scene2.py / scene3.py(common.py 공용) → audio2.py → render2.py. still2.py는 장면 미리 보기
