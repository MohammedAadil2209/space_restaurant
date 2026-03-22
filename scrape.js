const fs = require('fs');
fetch("https://lite.duckduckgo.com/lite/", {
  "headers": { "content-type": "application/x-www-form-urlencoded" },
  "body": "q=site%3Athehindu.com+%22A+new+restaurant+in+Tiruppur+celebrates+fusion+food%22",
  "method": "POST"
})
.then(r => r.text())
.then(html => {
  const match = html.match(/href="(https:\/\/www\.thehindu\.com\/[^"]+)"/);
  if (match) {
    const url = match[1];
    return fetch(url).then(r => r.text()).then(h => {
       const imgMatch = h.match(/<meta\s+(?:property|name)="og:image"\s+content="([^"]+)"/);
       if (imgMatch) {
            fs.writeFileSync('img_url.txt', imgMatch[1]);
       }
    });
  }
}).catch(console.error);
