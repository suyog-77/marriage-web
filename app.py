from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Congratulations Arpan 🎉</title>

    <style>
        body {
            margin: 0;
            height: 100vh;
            overflow: hidden;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #ff9a9e, #fad0c4, #fbc2eb);
            font-family: Arial, sans-serif;
        }

        .card {
            background: rgba(255,255,255,0.9);
            padding: 50px;
            border-radius: 25px;
            text-align: center;
            color: black;
            box-shadow: 0 0 40px rgba(0,0,0,0.3);
            animation: pop 1.5s ease;
            z-index: 10;
        }

        h1 {
            font-size: 45px;
            margin-bottom: 15px;
        }

        p {
            font-size: 20px;
            margin: 10px 0;
        }

        @keyframes pop {
            from {
                transform: scale(0.5);
                opacity: 0;
            }
            to {
                transform: scale(1);
                opacity: 1;
            }
        }

        .heart {
            position: absolute;
            color: #ff4d6d;
            animation: float 6s linear infinite;
        }

        @keyframes float {
            0% {
                transform: translateY(100vh);
                opacity: 0;
            }
            50% {
                opacity: 1;
            }
            100% {
                transform: translateY(-10vh);
                opacity: 0;
            }
        }
    </style>
</head>

<body>

<div class="card">
    <h1>🎉 Congratulations Arpan 🎉</h1>
    <p>Happy Married Life ❤️</p>
    <p>May your life be filled with happiness, love & success ✨</p>
    <p><b>Best Wishes Always!</b></p>
</div>

<script>
    function createHeart() {
        const heart = document.createElement("div");
        heart.innerHTML = "❤";
        heart.classList.add("heart");

        heart.style.left = Math.random() * 100 + "vw";
        heart.style.fontSize = (Math.random() * 20 + 10) + "px";

        document.body.appendChild(heart);

        setTimeout(() => {
            heart.remove();
        }, 6000);
    }

    setInterval(createHeart, 300);
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)