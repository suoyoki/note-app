from flask import Flask, render_template_string
import random

app = Flask(__name__)

# 背景图片列表（可自行添加更多网络图片链接）
background_images = [
    "https://cunchuyinyue.oss-cn-guangzhou.aliyuncs.com/5942704e600628a2d6b3d6853b202c58.png",
    "https://cunchuyinyue.oss-cn-guangzhou.aliyuncs.com/6b5b73100d16170b8b68608bac157a28.png",
    "https://cunchuyinyue.oss-cn-guangzhou.aliyuncs.com/c373709a1d6f71b77b34ad4bdc1ecf0e.png"
]

messages = [
    "❤️ 记得吃饭",
    "😘 天气冷了，我很想你",
    "😊 保持好心情",
    "🍚 按时吃饭",
    "❤️ 早点休息",
    "😜 别熬夜哦",
    "😊 要开心呀",
    "❤️ 想你啦",
    "😋 多吃点好吃的",
    "😊 照顾好自己",
    "😝 要幸福哦",
    "😊 每天都要快乐",
    "❤️ 记得想我",
    "😊 保持微笑",
    "❤️ 注意身体",
    "😛 要加油呀",
    "😊 一切安好",
    "❤️ 我在想你",
    "😊 天天开心",
    "❤️ 好好吃饭",
    "😚 别太累了",
    "😊 保持可爱",
    "😝 要幸福哦",
    "😊 事事顺心",
    "❤️ 想你每一天",
    "😊 快乐每一天",
    "❤️ 按时睡觉",
    "😜 别偷懒哦",
    "😊 要幸福呀",
    "❤️ 记得爱自己",
    "😋 多喝热水",
    "😊 保持乐观",
    "❤️ 我很想你",
    "😝 要努力哦",
    "😊 一切顺利",
    "❤️ 好好生活",
    "😚 别担心哦",
    "😊 幸福每一天",
    "❤️ 要开心哦",
    "😊 别忘记我",
    "😜 要幸福呀",
    "❤️ 好好爱自己",
    "😊 天天快乐",
    "❤️ 想你哦",
    "😋 多吃点",
    "😊 照顾好自己哦",
    "❤️ 别太累",
    "😝 要开心",
    "😊 一切都好",
    "❤️ 我在等你",
    "😊 要幸福",
    "❤️ 好好吃饭哦",
    "😚 别熬夜",
    "😊 保持开心",
    "❤️ 记得想我哦",
    "😊 天天幸福",
    "❤️ 注意身体哦",
    "😛 要加油",
    "😊 一切安好哦",
    "❤️ 我很想你哦",
    "😊 事事顺利",
    "❤️ 好好生活哦",
    "😚 别担心",
    "😊 幸福每一天哦",
    "❤️ 要开心呀",
    "😊 别忘记我哦",
    "😜 要幸福哦",
    "❤️ 好好爱自己哦",
    "😊 天天快乐哦",
    "❤️ 想你呀",
    "😋 多吃点哦",
    "😊 照顾好自己呀",
    "❤️ 别太累哦",
    "😝 要开心呀",
    "😊 一切都好呀",
    "❤️ 我在等你呀",
    "😊 要幸福呀",
    "😝 要想我呀"
]


# 生成随机颜色
def get_random_color():
    return f'#{random.randint(0, 255):02x}{random.randint(0, 255):02x}{random.randint(0, 255):02x}'


@app.route('/')
def index():
    # 随机选一个默认背景图
    default_bg = random.choice(background_images)
    html = f'''
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>神秘礼物便签</title>
        <style>
            body {{
                margin: 0;
                padding: 0;
                overflow: hidden;
                height: 100vh;
                background: url('{default_bg}') no-repeat center center fixed;
                background-size: cover;
                font-family: "Microsoft YaHei", sans-serif;
                position: relative;
            }}
            .bg-switcher {{
                position: fixed;
                top: 20px;
                right: 20px;
                z-index: 9998;
            }}
            .bg-btn {{
                padding: 8px 12px;
                margin-left: 10px;
                background-color: rgba(255,255,255,0.8);
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 12px;
            }}
            .popup {{
                position: fixed;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -50%);
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.2);
                z-index: 9999;
                text-align: center;
            }}
            .note {{
                position: absolute;
                padding: 10px 15px;
                border-radius: 8px;
                box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
                cursor: move;
                user-select: none;
                animation: bounce 0.5s ease-out;
                max-width: 70%;
                word-break: break-all;
            }}
            @keyframes bounce {{
                0% {{ transform: scale(0.5); opacity: 0; }}
                70% {{ transform: scale(1.1); }}
                100% {{ transform: scale(1); opacity: 1; }}
            }}
            button {{
                padding: 8px 16px;
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }}
        </style>
    </head>
    <body>
        <div class="bg-switcher">
            <button class="bg-btn" onclick="changeBackground()">换一张背景</button>
        </div>

        <div class="popup" id="popup">
            <h3>你收到一份神秘礼物</h3>
            <button onclick="closePopup()">确定</button>
        </div>
        <div id="notesContainer"></div>
        <audio id="bgMusic" loop>
            <source src="https://cunchuyinyue.oss-cn-guangzhou.aliyuncs.com/ockqAalIpRIbGAVOEeAITmJLeeAa4FYGBGECAF%20%281%29.mp3" type="audio/mpeg">
            您的浏览器不支持音频播放
        </audio>

        <script>
            // 背景图片列表（与Python端同步）
            const bgImgs = {background_images};

            function changeBackground() {{
                const randomIdx = Math.floor(Math.random() * bgImgs.length);
                document.body.style.backgroundImage = `url('${{bgImgs[randomIdx]}}')`;
            }}

            function closePopup() {{
                document.getElementById('popup').style.display = 'none';
                document.getElementById('bgMusic').play();
                startNotes();
            }}

            function startNotes() {{
                const messages = {messages};
                let index = 0;
                const interval = setInterval(() => {{
                    if (index >= messages.length || index >= 90) {{ 
                        clearInterval(interval);
                        return;
                    }}
                    createNote(messages[index]);
                    index++;
                }}, 500);
            }}

            function createNote(text) {{
                const note = document.createElement('div');
                note.className = 'note';
                note.style.backgroundColor = '{get_random_color()}';
                note.style.color = 'white';
                note.style.fontSize = '14px';
                note.style.lineHeight = '1.5';

                const maxTop = window.innerHeight - 80;
                const maxLeft = window.innerWidth - 150;
                note.style.top = `${{Math.random() * maxTop}}px`;
                note.style.left = `${{Math.random() * maxLeft}}px`;

                note.innerHTML = text;
                note.style.zIndex = document.querySelectorAll('.note').length + 1;
                document.getElementById('notesContainer').appendChild(note);

                let isDragging = false;
                let offsetX, offsetY;
                note.addEventListener('mousedown', (e) => {{
                    if (e.type === 'mousedown' || e.touches.length === 1) {{
                        isDragging = true;
                        const event = e.type === 'mousedown' ? e : e.touches[0];
                        offsetX = event.clientX - note.getBoundingClientRect().left;
                        offsetY = event.clientY - note.getBoundingClientRect().top;
                        note.style.zIndex = 9999;
                    }}
                }});

                ['mousemove', 'touchmove'].forEach(eventType => {{
                    document.addEventListener(eventType, (e) => {{
                        if (isDragging) {{
                            e.preventDefault();
                            const event = eventType === 'mousemove' ? e : e.touches[0];
                            const newLeft = event.clientX - offsetX;
                            const newTop = event.clientY - offsetY;
                            const maxLeft = window.innerWidth - note.offsetWidth;
                            const maxTop = window.innerHeight - note.offsetHeight;
                            note.style.left = `${{Math.max(0, Math.min(newLeft, maxLeft))}}px`;
                            note.style.top = `${{Math.max(0, Math.min(newTop, maxTop))}}px`;
                        }}
                    }});
                }});

                ['mouseup', 'mouseleave', 'touchend'].forEach(eventType => {{
                    document.addEventListener(eventType, () => {{
                        isDragging = false;
                    }});
                }});
            }}
        </script>
    </body>
    </html>
    '''
    return render_template_string(html)


if __name__ == '__main__':
    # PyCharm中直接运行此文件即可
    app.run(debug=True, port=5000)