import urllib.request
import urllib.parse
import re
import json

data = urllib.parse.urlencode({'q': 'site:thehindu.com "A new restaurant in Tiruppur celebrates fusion food"'}).encode('utf-8')
req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    match = re.search(r'href="(https://www.thehindu.com/[^\"]+)"', html)
    if match:
        url = match.group(1)
        print("Found URL:", url)
        req2 = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html2 = urllib.request.urlopen(req2).read().decode('utf-8')
        img_match = re.search(r'<meta property="og:image"\s+content="([^"]+)"', html2)
        if img_match:
            print("FOUND IMAGE:", img_match.group(1))
        else:
            print("No og:image found.")
    else:
        print("No article URL found.")
except Exception as e:
    print(e)
