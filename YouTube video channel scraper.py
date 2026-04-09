import pandas as pd
import requests
#from youtube_video_scraping import *
from bs4 import BeautifulSoup
from random import randint
from time import sleep
from selenium import webdriver
title_list = []
view_list = []
url_list = []
view_and_date_list = []
date_list = []
x=0

driver = webdriver.Firefox()
driver.get('https://www.youtube.com/@oaktreecapital/videos')

# Get scroll height
last_height = driver.execute_script("return document.body.scrollHeight")

while True:
    scroll_height = 2000
    document_height_before = driver.execute_script("return document.documentElement.scrollHeight")
    driver.execute_script(f"window.scrollTo(0, {document_height_before+ scroll_height});")
    sleep(1.5)
    document_height_after = driver.execute_script("return document.documentElement.scrollHeight")
    if document_height_after == document_height_before:
        break
content = driver.page_source.encode('utf-8').strip()
soup = BeautifulSoup(content, 'lxml')
titles = soup.findAll('a', class_='yt-simple-endpoint focus-on-expand style-scope ytd-rich-grid-media')
views = soup.findAll(class_="inline-metadata-item style-scope ytd-video-meta-block")
vid_url = soup.findAll('a', id='video-title-link')
for title in titles:
    title_list.append(title.text)
for view in views:
    view_and_date_list.append(view)
for n, item in enumerate (view_and_date_list):
    if n % 2 == 0:
        date_list.append(item.text)
    else:
        view_list.append(item.text)
for link in vid_url:
   if link.has_attr("href"):
        url_list.append("https://www.youtube.com/"+link['href'])

ytScrape = pd.DataFrame({
    "Title": title_list,
    "Views": view_list,
    "Date": date_list,
    "URL": url_list
})
ytScrape.to_excel(r"C:\Users\avib\oaktree_youtube_channel.xlsx", index=False)