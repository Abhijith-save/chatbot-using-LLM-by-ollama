from flask import Flask, request, jsonify, render_template
import subprocess

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def chat():
    if request.method == 'POST':
        user_message = request.form.get('message')

        try:
            proc = subprocess.Popen(
                ['ollama', 'run', 'llama3'],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            stdout, stderr = proc.communicate(input=user_message + '\n', timeout=20)

            if stderr:
                bot_reply = f"Error: {stderr}"
            else:
                bot_reply = stdout.strip()

        except subprocess.TimeoutExpired:
            proc.kill()
            bot_reply = "Error: Timeout while waiting for response."

        return jsonify({"reply": bot_reply})

    return render_template('chat.html')

if __name__ == '__main__':
    app.run(debug=True)
