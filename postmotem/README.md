# 🎤 Postmotem - 음성 회고 도구

음성 파일을 텍스트로 변환하여 회고를 도와주는 웹 애플리케이션입니다.

## 🌟 기능

- 음성 파일 업로드 (MP3, WAV, M4A, OGG 형식 지원)
- OpenAI Whisper API를 사용한 음성-텍스트 변환
- 변환된 텍스트 편집 및 저장 기능
- 회고 분석 및 제안 기능 (계획됨)

## 🚀 시작하기

### 필수 요구사항

- Python 3.8 이상
- OpenAI API 키

### 설치 방법

1. 이 저장소를 클론합니다:
   ```
   git clone <repository-url>
   cd postmotem
   ```

2. 다음 방법 중 하나로 설치할 수 있습니다:

   a. 필요한 패키지만 설치:
   ```
   pip install -r requirements.txt
   ```

   b. 개발 모드로 설치 (추천):
   ```
   pip install -e .
   ```

   c. 패키지로 설치:
   ```
   pip install .
   ```

3. `.env` 파일을 생성하고 OpenAI API 키를 추가합니다:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

### 실행 방법

여러 가지 방법으로 애플리케이션을 실행할 수 있습니다:

```
# 방법 1: postmotem 디렉토리 내에서 직접 실행 (가장 간단한 방법)
cd postmotem
streamlit run app.py

# 방법 2: 프로젝트 루트 디렉토리에서 Python 모듈로 실행
python -m postmotem.start

# 방법 3: 직접 실행 스크립트를 사용
python postmotem/run.py

# 방법 4: Streamlit CLI로 직접 실행 (PYTHONPATH 설정 필요)
export PYTHONPATH=$PYTHONPATH:/path/to/parent/directory
streamlit run postmotem/app.py

# 방법 5: 패키지 설치 후 실행 (pip install -e . 실행 후)
postmotem
```

### 코드 최적화

코드베이스는 다음과 같은 원칙으로 최적화되었습니다:

- **간소화된 임포트 시스템**: 모든 모듈이 일관된 방식으로 패키지를 임포트하도록 개선
- **중복 코드 제거**: 경로 설정 및 실행 메커니즘 중복 제거
- **모듈식 구조**: 각 파일이 분명한 역할을 가진 모듈식 구조 유지
- **일관된 패키지 경로**: 어떤 방식으로 실행하든 패키지 경로가 올바르게 설정됨

## 📂 프로젝트 구조

```
postmotem/
├── app.py              # 메인 애플리케이션 엔트리 포인트
├── run.py              # 편리한 실행 스크립트
├── start.py            # 모듈로 실행하기 위한 진입점
├── config.py           # 설정 및 상수
├── requirements.txt    # 필수 패키지 목록
├── README.md           # 프로젝트 문서
├── __init__.py         # 패키지 초기화 파일
├── utils/              # 유틸리티 함수
│   ├── __init__.py
│   ├── audio.py        # 오디오 처리 관련 기능
│   └── file.py         # 파일 처리 관련 기능
└── ui/                 # 사용자 인터페이스 관련 코드
    ├── __init__.py
    ├── components.py   # UI 컴포넌트
    └── state.py        # 세션 상태 관리
```

## 🧩 모듈 설명

- **config.py**: 앱 설정, API 키, 지원되는 파일 형식 등 상수 정의
- **utils/audio.py**: 오디오 변환 관련 기능 구현
- **utils/file.py**: 파일 업로드 및 처리 관련 유틸리티
- **ui/components.py**: Streamlit UI 컴포넌트
- **ui/state.py**: 세션 상태 관리 및 초기화
- **app.py**: 메인 애플리케이션 로직
- **run.py**: 앱 실행을 위한 편리한 스크립트

## 🔧 기술 스택

- [Streamlit](https://streamlit.io/) - 웹 인터페이스
- [OpenAI Whisper API](https://platform.openai.com/docs/guides/speech-to-text) - 음성-텍스트 변환
- Python - 백엔드 로직

## 💡 개발 배경

회고는 개인과 팀의 성장에 중요한 과정이지만, 텍스트로 직접 작성하는 것이 부담스러울 수 있습니다. 
Postmotem은 자연스럽게 말하는 것을 텍스트로 변환하여 회고 과정을 더 접근하기 쉽게 만들고자 합니다.

## 📝 라이선스

MIT 라이선스로 배포됩니다.
