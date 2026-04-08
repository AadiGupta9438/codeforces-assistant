from flask import Flask, render_template, request
import requests
app = Flask(__name__)
def get_problems():
    try:
        url = "https://codeforces.com/api/problemset.problems"
        response = requests.get(url , timeout = 5)
        data = response.json()
        return data['result']['problems']
    except:
        return[]
def extract_problem_code(url):
    try :
        parts = url.strip().split('/')
        contest_id = parts[-2]
        problem_index = parts[-1]
        return contest_id + problem_index
    except:
        return None
@app.route("/", methods=["GET", "POST"])
def home():
    problem = None
    error = None
    if request.method == "POST":
        input_data = request.form.get("problem_code")
        if not input_data:
            error = "Please Enter a Problem Code or URL"
            return render_template("index.html" , problem = None , error = error)
        if "codeforces.com" in input_data:
            code = extract_problem_code(input_data)
        else:
            code = input_data.strip().upper()
        problems = get_problems()
        if not problems:
            error = "Unable to fetch data. Check your Internet Connection."
            return render_template("index.html" , problem = None , error = error)
        for p in problems:
            if str(p['contestId']) + p['index'] == code:
                problem = p
                break
        if not problem:
            error = "Problem not found. Check input."
    return render_template("index.html", problem=problem)
if __name__ == "__main__":
    app.run(debug=True)