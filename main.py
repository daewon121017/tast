from flask import Flask, render_template
import datetime

# Flask 애플리케이션을 생성합니다.
app = Flask(__name__)

# '/' 경로로 접근했을 때 실행될 함수를 정의합니다.
@app.route('/')
def home():
    # 현재 시간을 가져옵니다.
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 'templates/index.html' 템플릿에 current_time 변수를 전달하여 렌더링합니다.
    return render_template('index.html', current_time=current_time)

# 이 부분이 있어야 Replit에서 애플리케이션을 실행할 수 있습니다.
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
