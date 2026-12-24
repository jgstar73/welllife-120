#항상 계획을 세운다.

py -m src.app.app
py -m uvicorn src.app.app:app --reload (로컬 테스트)
uvicorn src.app.app:app --host 0.0.0.0 --port $PORT (배포용 start command)
py -m uvicorn src.app.main:app --reload

1. 프로젝트명 chat
1. setup.md
2. venv & requirments. txt설치

py -m venv .venv
py -m pip install --upgrade pip
py -m pip install -r requirements.txt

3. .env
4. 디렉토리 설정 파일 파일내 기능
5. terminal app :db.py
6. fast api app :llm.py
7. 깃 푸쉬
8. 렌더
src 폴더 아래 전체폴더는 doc,sql,src
1.api
  llm
  db
2.app
1)terminal app (터미널에서 동작하는 application)(test) llm 연동, 디비 들어갔다 나왔다?
2)fast api app
py -m src.app.app
3.model:fast







항상 작업계획을 세운다.
1. project 생성: fastapi (프로그램이름)
2. 가상환경 만든다. 
3.pip 업그레이드 (슈파베이스, 등등)
4. 나만의 가상환경 셋팅 (requirements.txt)
5.env 셋팅: supabase URL, KEY+gitignore, python-version 같이 올리기
6. 디렉토리 및 파일명  data폴더에 spl 붙여넣고 슈파베이스에서 입력하기 
1.app폴더-1)api(db.py),2)model(board.py)  ,2.data폴더 spl파일
상단에서 터미널 -뉴터미널 열고, 
py -m uvicorn app.app:app --reload            #렌더
py -m uvicorn app:app --reload                #(터미널실행)
 #앱폴더. 파일명: 실행(@)
7. 개발자 테스트 (스웨거)
8. Git Push
9. Render에 배포(deploy)
uvicorn app.app:app --host 0.0.0.0 --port $PORT
유비콘 실행명령
슈파베이스 URL,KEY입력 

11-item 
을 app.py로 터미널에서 실행 잘 되는지 확인

item 프로젝트 생성 후 
FastApi 연동 개발 
Render 배포

py -m src.test.app

