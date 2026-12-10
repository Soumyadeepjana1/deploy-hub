from flask import Flask

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Colorful Flask Page</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    font-family: 'Segoe UI', Tahoma, sans-serif;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
    background-size: 400% 400%;
    animation: gradientShift 12s ease infinite;
  }
  @keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
  }
  .card {
    background: rgba(255, 255, 255, 0.15);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.3);
    border-radius: 24px;
    padding: 48px 56px;
    text-align: center;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  }
  h1 {
    font-size: 3rem;
    background: linear-gradient(90deg, #ff6b6b, #feca57, #48dbfb, #1dd1a1, #ff6b6b);
    background-size: 300% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: textFlow 4s linear infinite;
    margin-bottom: 16px;
  }
  @keyframes textFlow {
    to { background-position: 300% center; }
  }
  p {
    color: #fff;
    font-size: 1.15rem;
    margin-bottom: 28px;
    text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
  }
  .dots {
    display: flex;
    justify-content: center;
    gap: 12px;
  }
  .dot {
    width: 18px;
    height: 18px;
    border-radius: 50%;
    animation: bounce 1.4s ease-in-out infinite;
  }
  .dot:nth-child(1) { background: #ff6b6b; animation-delay: 0s; }
  .dot:nth-child(2) { background: #feca57; animation-delay: 0.2s; }
  .dot:nth-child(3) { background: #48dbfb; animation-delay: 0.4s; }
  .dot:nth-child(4) { background: #1dd1a1; animation-delay: 0.6s; }
  .dot:nth-child(5) { background: #ff9ff3; animation-delay: 0.8s; }
  @keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-12px); }
  }
</style>
</head>
<body>
  <div class="card">
    <h1>Hello, World!</h1>
    <p>Welcome to your colorful Flask page.</p>
    <p>hii my name is soumyadeep</p>
    <div class="dots">
      <span class="dot"></span>
      <span class="dot"></span>
      <span class="dot"></span>
      <span class="dot"></span>
      <span class="dot"></span>
    </div>
  </div>
</body>
</html>
"""


@app.route("/")
def index():
    return HTML


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
