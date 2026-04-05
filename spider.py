import requests
from bs4 import BeautifulSoup


def craw_data(page=5):
    data_list=[]
    headers={"User-Agent":"Mozilla/5.0"}
    for page in range(1,page+1):
        url=f"https://quotes.toscrape.com/page/{page}/"
        response=requests.get(url,headers=headers)
        soup=BeautifulSoup(response.text,"html.parser")
        quotes=soup.find_all("div",class_="quote")

        for q in quotes:
            content=q.find("span",class_="text").text
            author=q.find("small",class_="author").text

            data_list.append({
                "content":content,
                "author":author
            })
    return data_list

