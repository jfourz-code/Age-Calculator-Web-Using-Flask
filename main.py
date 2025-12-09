from groq import Groq
from flask import Flask, render_template, request

web = Flask(__name__)

# You can just enter the API key from Groq AI. 
# API_KEY = ""

# client = Groq(api_key=API_KEY)

# def call_ai(tahun):
#     try:
#         chat_completion = client.chat.completions.create(
#             messages=[
#                 {
#                     "role":"user",
#                     "content":f"berikan saya satu fakta teknologi yang terjadi di tahun {tahun}"
#                 }
#             ], 
#             model="llama-3.1-8b-instant",
#             stream=False
#         )
        
#         ai_output = chat_completion.choices[0].message.content
#         return ai_output
    
#     except Exception as e:
#         print(f"Maaf ai sedang error: {e}")


@web.route("/", methods=['GET', 'POST'])
def home():
    if request.method == "POST":
        tahun_lahir = int(request.form["tahun_lahir"])
        tahun_sekarang = 2025
        usia = tahun_sekarang - tahun_lahir
        
        # ai_output = call_ai(tahun_lahir)
        
        # return render_template("home.html", usia=usia, tahun_lahir=tahun_lahir, ai_output=ai_output)
    return render_template("home.html", usia=None, tahun_lahir=None, ai_output=None)



if __name__ == "__main__":
    web.run(debug=True)