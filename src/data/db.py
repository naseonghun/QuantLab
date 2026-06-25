import sqlite3
from config import DB_PATH


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True) # parents=True: 상위 디렉토리가 없으면 생성, exist_ok=True: 이미 존재하면 에러 발생하지 않음
    return sqlite3.connect(DB_PATH) # sqlite3.connect() 함수는 데이터베이스 파일에 연결하고, 파일이 없으면 새로 생성합니다.


def create_tables():            # 테이블을 생성하는 함수
    conn = get_connection()     # 데이터베이스 연결
    cur = conn.cursor()     # 커서 생성

    # sql 문법에 맞게 안에 문자열을 생성함.
    cur.execute("""     
    CREATE TABLE IF NOT EXISTS prices (
        date TEXT NOT NULL,
        ticker TEXT NOT NULL,
        open REAL,
        high REAL,
        low REAL,
        close REAL,
        adj_close REAL,
        volume INTEGER,
        PRIMARY KEY (date, ticker)
    )
    """)
    # adj_close는 adjusted close의 약자로, 주식의 종가를 조정한 값입니다. 주식의 종가는 배당금, 주식 분할, 합병 등의 이벤트로 인해 변동될 수 있습니다.
    #  이러한 변동을 반영하여 종가를 조정한 값을 adj_close라고 합니다. adj_close는 투자자들이 실제로 얻을 수 있는 수익을 더 정확하게 반영하기 때문에, 주식 분석에서 중요한 지표로 사용됩니다.
   # 테이블을 생생성 만약 있으면 그냥 넘어가고 price라는 테이블이 없으면 생성합니다.
   # data 날짜 text 문자열 타입 Not null은 null값을 허용하지 않음, ticker text 문자열 타입 Not Null은 null값을 허용하지 않음, 
   # open real 실수 타입, high real 실수 타입, low real 실수 타입, close real 실수 타입, adj_close real 실수 타입, volume integer 정수 타입
   # PRIMARY KEY (date, ticker) : date와 ticker를 합쳐서 기본키로 설정합니다. 기본키는 중복을 허용하지 않기 때문에,
   #  같은 날짜와 같은 티커의 데이터가 중복으로 들어가는 것을 방지합니다.
    

    conn.commit() # sqlite3의 commit() 메서드는 데이터베이스에 대한 변경 사항을 영구적으로 저장하는 역할을 합니다. 
    # trnasaction(트랜잭션)이라는 개념을 사용하여, 여러 개의 SQL 명령어를 하나의 작업 단위로 묶어서 처리할 수 있습니다.
    conn.close() # 종료 후에는 반드시 close() 메서드를 호출하여 데이터베이스 연결을 닫아야 합니다.


def get_last_date(ticker: str):  #최근 티거 갱신하는 함수
    conn = get_connection()
    cur = conn.cursor()


    cur.execute("""
    SELECT MAX(date)
    FROM prices
    WHERE ticker = ?
    """, (ticker,))

    # query란 데이터 베이스에서 데이터를 검색하거나 조작하기 위해 작성하는 명령어입니다. SQL(Structured Query Language)이라는 언어를 사용하여 작성됩니다.
    # selct max(date) from prices where ticker = ? : prices 테이블에서 ticker가 ?인 행들 중에서 date 컬럼의 최대값을 가져옵니다. 
    # 해당 티커의 가장 최근 날짜를 가져오는 쿼리입니다.
    # where ticker = ? : ?는 파라미터를 의미하며, 실제 값은 execute() 메서드의 두 번째 인자로 전달됩니다.
    # 또한 execute() 메서드는 SQL 인젝션 공격을 방지하기 위해 파라미터를 안전하게 처리합니다.

    result = cur.fetchone()[0] #fetchone() 메서드는 쿼리 결과에서 첫 번째 행을 가져오는 역할을 합니다.
    conn.close()

    return result