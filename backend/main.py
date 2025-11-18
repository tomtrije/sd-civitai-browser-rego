from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/api/support", methods=['POST'])
def get_support():
    data = {
      "suggestions": [
        {
          "title": "策略：理解与引导",
          "icon": "lightbulb",
          "text": "保持一份平静的心态，温柔地将孩子带离当前这个令他情绪 overwhelmed 的环境。找到一个相对安静的角落，帮助他以自己的节奏来平复情绪，没有压力，只有您的陪伴。"
        },
        {
          "title": "温和的话语",
          "icon": "campaign",
          "text": "“亲爱的，我知道你现在因为没能得到那个玩具而感到非常伤心和生气。没关系，这些都是很强烈的感觉。我们先到旁边坐一小会儿，等你感觉好一点，我们再一起聊聊，好吗？”"
        },
        {
          "title": "为何如此有效",
          "icon": "school",
          "text": "这种方式首先温柔地接纳了孩子当下的所有情绪，让他感受到被理解，而不是被拒绝。同时，将他们带离刺激的环境，能有效减少外界干扰，为他们提供一个安全、宁静的空间来处理自己的情绪，学会自我调节。"
        }
      ]
    }
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
