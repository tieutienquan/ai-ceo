from flask import Flask, request

app = Flask(__name__)

goals = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        goal = request.form.get("goal")

        if goal:
            goals.append(goal)

    html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Trang web cá nhân</title>

<style>
.menu a{
    color:white;
    text-decoration:none;
    font-size:20px;
}

.menu a:hover{
    color:#60a5fa;
}
*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Segoe UI;
}

body{
    background:#3ab79c;
    color:white;
}

.sidebar{
    position:fixed;
    left:0;
    top:0;
    width:80px;
    height:100vh;
    background:#15443a;

    display:flex;
    flex-direction:column;
    align-items:center;

    padding-top:30px;
}

.icon{
    font-size:30px;
    margin-bottom:35px;
}

.main{
    margin-left:80px;
    padding:40px;
}

.navbar{
    display:flex;
    justify-content:space-between;
    align-items:center;
}

.logo{
    font-size:40px;
    font-weight:bold;
}

.menu{
    display:flex;
    gap:30px;
}

.hero{
    margin-top:50px;

    display:flex;
    justify-content:space-between;
    align-items:center;
}

.left{
    width:50%;
}

.title{
    font-size:70px;
    font-weight:bold;
}

.subtitle{
    margin-top:10px;
    font-size:25px;
    color:#d1d5db;
}

input{
    width:500px;
    padding:18px;
    margin-top:30px;

    border:none;
    border-radius:15px;

    font-size:18px;
}

button{
    padding:18px 25px;

    border:none;
    border-radius:15px;

    background:#2563eb;
    color:white;

    cursor:pointer;
}

.image{
    width:450px;
    height:450px;

    object-fit:cover;

    border-radius:30px;

    box-shadow:0 0 25px rgba(0,0,0,.4);
}

.list{
    margin-top:60px;
}

.goal{
    background:#1f2937;

    padding:20px;

    border-radius:15px;

    margin-top:15px;

    font-size:20px;
}

</style>

</head>

<body>

<div class="sidebar">

<div class="icon">🏠</div>
<div class="icon">🎯</div>
<div class="icon">📚</div>
<div class="icon">⚙️</div>

</div>

<div class="main">

<div class="navbar">

<div class="logo">AI CEO</div>

<div class="menu">
<a href="/">Trang chủ</a>
<a href="/muctieu">Mục tiêu</a>
<a href="/duan">Dự án</a>
<a href="/caidat">Cài đặt</a>
</div>

</div>

<div class="hero">

<div class="left">

<div class="title">
AI CEO
</div>

<div class="subtitle">
Quản lý mục tiêu cá nhân
</div>

<form method="POST">

<input
name="goal"
placeholder="Nhập mục tiêu hôm nay..."
>

<button>Lưu</button>

</form>

</div>

<img
class="image"
src="/static/avatar.jpg.jpg"
>

</div>

<div class="list">

<h1>Danh sách mục tiêu</h1>

"""

    for i, goal in enumerate(goals, start=1):
        html += f"""
<div class="goal">
{i}. {goal}
</div>
"""

    html += """

</div>

</div>

</body>
</html>
"""

    return html
    html += """

</div>

</div>

</body>
</html>
"""

    return html


@app.route("/muctieu")
def muctieu():

    html = """
    <html>
    <head>
    <title>Mục tiêu</title>

    <style>
    body{
        background:#0f172a;
        color:white;
        font-family:Segoe UI;
        padding:40px;
    }

    .goal{
        background:#1f2937;
        padding:20px;
        margin-top:15px;
        border-radius:15px;
    }

    a{
        color:#60a5fa;
    }
    </style>

    </head>
    <body>

    <h1>🎯 Mục tiêu</h1>

    <a href="/">← Quay lại Trang chủ</a>
    <br><br>
    """

    for i, goal in enumerate(goals, start=1):
        html += f"""
        <div class="goal">
            {i}. {goal}
        </div>
        """

    html += """
    </body>
    </html>
    """

    return html


@app.route("/duan")
def duan():
    return """
    <h1>Dự án</h1>
    <a href="/">Quay lại Trang chủ</a>
    """


@app.route("/caidat")
def caidat():
    return """
    <h1>Cài đặt</h1>
    <a href="/">Quay lại Trang chủ</a>
    """


if __name__ == "__main__":
    app.run(debug=True)