# 밤빛 단파 난수방송국

단일 HTML로 실행하는 가상 방송국, 난수 도구, 파일 보관함, 세계 난수방송 기록입니다. [브라우저에서 열기](https://ohhyeongeun.github.io/apps/numbers-station/) 또는 이 저장소의 `index.html`을 내려받아 오프라인에서 엽니다.

| 화면 | 할 수 있는 일 |
|---|---|
| 오락·창작 | 가상의 호출부호와 숫자 전문을 만들고, 낭독 대본·인쇄 카드로 봅니다. **한국어로 낭독**은 기기에 설치된 로컬 한국어 음성만 사용하고, 머리말·반복·맺음말 설정을 따릅니다. 기기에 로컬 음성이 없으면 화면 대본은 그대로 쓸 수 있습니다. |
| 난수 도구 | Web Crypto의 CSPRNG로 숫자·추첨·토큰을 생성합니다. 고유 표본은 범위 전체를 메모리에 만들지 않습니다. 복원 추출을 정렬하면 결과의 확률이 균일하지 않아 총 엔트로피를 표시하지 않습니다. |
| 파일 암호화 | 최대 16 MiB의 로컬 파일 또는 UTF-8 메모를 암호화하고 `.bns`로 내보냅니다. 같은 암호문구로 열고 복원 바이트를 저장할 수 있습니다. 원래 파일명은 저장하지 않으므로 복원 시 알려진 확장자를 직접 지정하세요. |
| 세계 방송 기록 | 남북, 폴란드, 쿠바, 러시아의 공개 보도와 청취 아카이브를 나눠 봅니다. 실시간 방송 수신, 녹음 재배포, 역사 전문의 해독 기능은 없습니다. |

## 사용상 주의

- 방송 숫자, 장난감 문자 이동, 짧은 숫자 그룹은 **실제 암호화나 로그인용 OTP가 아닙니다**. SHA-256 체크섬도 그 값의 출처를 별도로 신뢰할 수 있을 때 비교에 쓸 수 있으며, 상대방 인증 기능은 아닙니다. TXT 내보내기는 체크섬을 계산한 원문과 같은 바이트입니다.
- 암호화는 브라우저 Web Crypto를 직접 사용합니다. 신뢰할 수 있는 배포본인지 확인하고 민감한 파일은 내려받은 단일 HTML을 오프라인에서 사용하세요. 악성 브라우저 확장이나 이미 손상된 기기를 막지 못하며 독립 보안 감사는 받지 않았습니다.
- 긴 고유 암호문구가 필요합니다. 분실 시 복구할 수 없습니다. 브라우저에 원문·암호문구를 저장하지 않지만 다운로드한 파일은 디스크에 남습니다. 원본 파일을 자동으로 지우지도 않습니다.
- `.bns` 형식은 이 프로그램의 컨테이너입니다. 암호 알고리즘 자체를 새로 만든 것이 아니며, 다른 잠금 프로그램으로 바로 열 수는 없습니다.

## .bns 버전 1 및 검수

- 바이트 `0..3`: `42 4e 53 01`. `4..19`: 무작위 16바이트 솔트. `20..31`: 무작위 12바이트 IV.
- UTF-8 암호문구 → PBKDF2-HMAC-SHA-256 600,000회 → AES-256-GCM. 32바이트 헤더 전체가 AAD이고, 뒤에는 암호문과 16바이트 인증 태그를 둡니다. 검증이 실패하면 복원 파일을 만들지 않습니다.
- `node --test test.cjs`: 암복호화, Node 구현과의 상호운용, 잘못된 암호문구와 변조 거부, 크기와 난수 경계값, CSP 스크립트 제한 확인.
- `python browser-test.py`: Playwright에서 360px 오프라인 화면, 실제 파일 다운·복호화, 모드 분리, 가상 음성으로 낭독 순서와 정지를 확인합니다. 실제 합성 음색은 운영체제에 따라 달라집니다.
- [Web Crypto AES-GCM 매개변수](https://developer.mozilla.org/en-US/docs/Web/API/AesGcmParams) · [OWASP PBKDF2 지침](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) · [Web Speech 로컬 음성](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesisVoice/localService)

## 방송 기록 출처

북한: [연합뉴스 2016년 청취 보도](https://www.yna.co.kr/view/AKR20160812022600014), [KBS WORLD Radio](https://world.kbs.co.kr/special/northkorea/contents/news/news_view.htm?No=279616&lang=k). 남한: 단파 청취자 아카이브의 [V24](https://priyom.org/number-stations/other/v24), [M94](https://priyom.org/number-stations/morse/m94) 기록. 아카이브 분류는 운영 기관의 공식 확인과 구분합니다.

외부 영상: FirstToken이 공개한 [북한 V15 수신 기록(2017)](https://www.youtube.com/watch?v=nRAATNQRirQ)과 [한국어 V24 수신 기록(2010)](https://www.youtube.com/watch?v=FIEL6Hilai8), 그리고 [연합뉴스TV 공식 보도(2016)](https://www.youtube.com/watch?v=_Z5nx9aDdFk)를 구분해 연결했습니다. 음원이나 영상은 내장하지 않습니다.

## 작성자 및 라이선스

오현근 · [ORCID](https://orcid.org/0009-0007-6327-2520) · [MIT License](LICENSE). 초기 단일 HTML 인터페이스, 난수 유틸리티, 문서 초안에 Gemini의 도움을 받았습니다.


## 가상 수신 연습

송출실의 가상 단파 수신기는 스펙트럼과 워터폴에서 봉우리를 보여 줍니다. 수신 주파수를 슬라이더 또는 숫자 칸에서 맞춰야 전문이 들립니다. 외부 전파 수신 장치나 웹 SDR과 연결하지 않습니다. 책의 페이지·단어 순번, 코드표, 가상 본문의 장·절·단어 순번 중 하나로 세 단어를 찾아보세요. 잡음을 켜면 두 차례 낭독에서 서로 다른 숫자 자리가 가려져 보완할 수 있습니다. 한국어 시스템 음성이 없다면 접근성 자막을 사용할 수 있습니다. 어떤 표나 본문도 실제 방송의 코드북이 아닙니다.

해외 관측 자료: [폴란드 E11](https://priyom.org/number-stations/english/e11), [쿠바 HM01](https://priyom.org/number-stations/digital/hm01), [러시아 E07](https://priyom.org/number-stations/english/e07). [SDR 수신 영상](https://www.youtube.com/watch?v=vadk0zC3P40)은 화면 구성 참고로만 사용했습니다. 송신지는 확인하지 않았습니다.


## 단파 수신 실무 연습

별도 **단파 수신 훈련** 화면에서 기본 AM, 인접 방송, 약한 방송 세 상황을 연습합니다. 봉우리 찾기 → 주파수 동조 → AM 복조 선택 → 필터 폭 → 이득·스퀠치 → UTC 기록이 실제 조작의 순서입니다. 내보낸 기록은 합성 데이터이며 현재 방송이나 실제 신호 강도로 해석하면 안 됩니다. 테스트음은 합성된 짧은 톤으로, 실제 복조기나 무선 장비가 아닙니다.

화면은 [OpenWebRX](https://github.com/jketterl/openwebrx)의 웹 워터폴과 [Gqrx 문서](https://www.gqrx.dk/doc/practical-tricks-and-tips)의 수신기·FFT 조작에서 참고했습니다. 공개 방송으로 옮겨갈 때는 [KBS WORLD Radio 공식 주파수표](https://world.kbs.co.kr/service/about_time_new.htm)에서 현재 쓸 UTC·주파수·대상 지역을 확인하고, [트벤터대 WebSDR](http://websdr.ewi.utwente.nl:8901/) 또는 [WebSDR 공개 수신기 목록 (HTTP)](http://www.websdr.org/)에서 해당 지역에 적절한 수신기를 고르세요. 외부 수신기는 이 앱에 연결하지 않으며 각 서비스 사이트에서 별도로 엽니다.

현재 편성 후보를 찾을 때는 [ShortwaveSchedule의 현재 편성](https://shortwaveschedule.com/index.php?now) 또는 [ShortwaveHQ](https://hqshortwaveradio.com/)를 보고, 실제 시간·대상 지역은 방송사 공식 표와 대조하세요. 편성표는 실시간 전파 수신 상태를 보여주는 것이 아닙니다.


## 화면과 글꼴

상단에서 가상 방송국, 난수 도구, 파일 암호화, 수신 훈련, 방송 기록을 전환할 수 있습니다. 가상 송출실에서는 수신 훈련과 듣기 연습에 바로 들어갈 수 있습니다. 메뉴·본문·입력칸·주파수 숫자는 기기에 설치된 같은 한국어 고딕 계열을 사용하며, 숫자는 가능한 경우 폭을 고정합니다. 외부 글꼴 다운로드 없이 실행되므로 운영체제마다 실제 선택되는 글꼴은 다를 수 있습니다. 320·360·768·1440px에서 다섯 화면과 키보드 포커스를 테스트합니다.
