import requests
import re
import os
from bs4 import BeautifulSoup
url="https://laptop88.vn/laptop-sinh-vien-van-phong.html"
domain="https://laptop88.vn"

def get_LinksbyRegEx(url_visit):
    global Links_ToDo
    print("** Now visiting:",url_visit)
    
    Links_seen.append(url_visit)    
    html = requests.get(url_visit).text
    NextLinks=re.findall('<div class="paging.*?</div>', html)
    NextLinks=re.findall('href="(.*?)"', NextLinks[0]) if NextLinks else []
    NextLinks=[domain+L if L.startswith('/') else L for L in NextLinks]
    for Link in NextLinks:
        if  Link not in Links_ToDo and Link not in Links_seen:
            Links_ToDo.append(Link)
        
    if Links_ToDo:
        get_LinksbyRegEx(Links_ToDo.pop())
    else:
        return
#Cách 1: Lấy link tự động từ Biểu thức chính quy - Sử dụng thuật toán đệ quy
Links_ToDo=[url]
Links_seen=[]
get_LinksbyRegEx(Links_ToDo.pop())
print(len(Links_seen), "links found!")
#Cách 2: Dựa trên quy tắc cấu trúc url để tạo link
html = requests.get(url).text
Paging = re.findall('<div class="paging.*?</div>', html)
PageNumbers = re.findall(r'\?page=(\d+)', Paging[0]) if Paging else []
MaxPage = max(int(p) for p in PageNumbers) if PageNumbers else 1

Links_ToDo=[url]
for i in range(2, MaxPage+1):
    Link="https://laptop88.vn/laptop-sinh-vien-van-phong.html?page=" + str(i)
    Links_ToDo += [Link]
print(Links_ToDo)