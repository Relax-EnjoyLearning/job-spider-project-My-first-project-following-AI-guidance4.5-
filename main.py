from spider import craw_data
from db import get_connection
from export import export_to_excel

def save_to_db(data):
    conn=get_connection()
    cursor=conn.cursor()

    for itrm in data:
        sql="INSERT INTO quotes(content,author) VALUES(%s,%s)"
        cursor.execute(sql,(itrm["content"],itrm["author"]))

    conn.commit()
    cursor.close()
    conn.close()

if __name__=="__main__":
    data=craw_data(5)

    save_to_db(data)

    export_to_excel(data)

    print("项目运行完成，数据已存储并导出！")