from flask import Flask, request, render_template_string
import requests
from bs4 import BeautifulSoup
import urllib.parse

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
  <title>Meowzen Ai</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body { font-family: -apple-system, sans-serif; max-width: 600px; margin: 40px auto; padding: 0 20px; background: #fff; }
    h1 { color: #333; }
    input { width: 70%; padding: 14px; font-size: 16px; border: 2px solid #ddd; border-radius: 8px; }
    button { padding: 14px 20px; font-size: 16px; background: #007AFF; color: white; border: none; border-radius: 8px; cursor: pointer; }
    .answer { margin-top: 30px; padding: 20px; background: #f5f5f5; border-radius: 12px; }
    a { color: #007AFF; word-break: break-all; }
  </style>
</head>
<body>
  <h1>🐱 Meowzen Ai</h1>
  <form method="post">
    <input name="query" placeholder="Ask me anything" autocomplete="off" autofocus>
    <button>Ask</button>
  </form>
  {% if answer %}
    <div class="answer">
      <h3>Answer:</h3>
      <p>{{ answer }}</p>
      <small>Source: <a href="{{ link }}" target="_blank">{{ link }}</a></small>
    </div>
  {% endif %}
</body>
</html>
'''

def get_answer(query):
    try:
        encoded_query = urllib.parse.quote_plus(query)
        url = f"https://html.duckduckgo.com/html/?q={encoded_query}"
        headers = {'User-Agent': 'Mozilla/5.0 Macintosh; Intel Mac OS X 10_15_7'}
        response = requests.get(url, headers=headers, timeout=8)
        soup = BeautifulSoup(response.text, 'html.parser')
        result = soup.find('a', class_='result__a')
        snippet = soup.find('a', class_='result__snippet')
        if not result:
            return "Couldn't find anything for that", ""
        link = result['href']
        if snippet:
            return snippet.get_text(), link
        return "Found a page but no summary available", link
    except Exception as e:
        return f"Search broke: {e}", ""

@app.route('/', methods=['GET', 'POST'])
def home():
    answer = link = ""
    if request.method == 'POST':
        query = request.form['query']
        if query:
            answer, link = get_answer(query)
    return render_template_string(HTML, answer=answer, link=link)

if __name__ == '__main__':
    print('\n=== MEOWZEN AI IS LIVE ===')
    print('Now open a NEW Terminal tab with Cmd+T and run:')
    print('npx localtunnel --port 5000')
    print('\nSend the https link it gives you to your friend')
import os
port = int(os.environ.get('PORT', 10000))
app.run(host='0.0.0.0', port=port, debug=False)