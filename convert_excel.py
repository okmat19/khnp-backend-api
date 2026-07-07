# convert_excel.py
import pandas as pd
import sqlite3

def convert_excel_to_sqlite():
    excel_file = "data.xlsx"
    db_file = "education.db"
    
    print("엑셀 파일을 읽는 중입니다...")
    # 엑셀 파일의 첫 번째 시트를 읽어옵니다.
    df = pd.read_excel(excel_file)
    
    # 데이터 공백 제거 등 기본적인 전처리를 수행합니다.
    df.columns = [c.strip() for c in df.columns]
    
    print(f"SQLite 데이터베이스({db_file})를 생성하고 데이터를 이전합니다...")
    conn = sqlite3.connect(db_file)
    
    # 'courses'라는 이름의 테이블로 데이터를 저장합니다. 
    # 만약 기존 테이블이 있으면 새로 덮어씁니다(replace).
    df.to_sql("courses", conn, if_exists="replace", index=False)
    
    conn.close()
    print("성공적으로 변환 완료되었습니다! 'education.db' 파일이 생성되었습니다.")

if __name__ == "__main__":
    convert_excel_to_sqlite()